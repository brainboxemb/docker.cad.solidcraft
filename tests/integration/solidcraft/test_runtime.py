"""Test the installed SolidCraft CLI and its runtime dependencies."""

import importlib
import importlib.util
import json
import math
import os
import subprocess
import tempfile
import unittest
from collections import deque
from pathlib import Path
from shutil import which
from typing import Any

from PIL import Image

FIXTURES = Path(__file__).parent / "fixtures"


def run_cli(*args: str, check: bool = True) -> subprocess.CompletedProcess[str]:
    """Run SolidCraft with the given arguments and print its output.

    Return the process result. Raise CalledProcessError on failure unless
    check is False (used for commands expected to reject invalid input).
    """
    result = subprocess.run(
        ["solidcraft-cli", *args],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
        timeout=120,
    )
    print(result.stdout, end="", flush=True)
    if check:
        result.check_returncode()
    return result


def read_results(path: Path) -> list[dict[str, Any]]:
    """Read command result rows from either supported JSON result format."""
    with path.open(encoding="utf-8") as handle:
        data = json.load(handle)
    return data["results"] if isinstance(data, dict) else data


def write_commands(path: Path, commands: list[dict[str, Any]]) -> None:
    """Write a command document with runtime-generated parameters."""
    path.write_text(json.dumps({"commands": commands}), encoding="utf-8")


def foreground_islands(path: Path) -> list[int]:
    """Return sizes of connected nontransparent regions of at least 50 pixels.

    Use eight-neighbor connectivity and alpha >= 32 to ignore antialiasing
    specks while still detecting detached source or tool geometry.
    """
    with Image.open(path) as source:
        alpha = source.convert("RGBA").getchannel("A")
    width, height = alpha.size
    occupied = {
        (x, y)
        for y in range(height)
        for x in range(width)
        if alpha.getpixel((x, y)) >= 32
    }
    sizes = []
    while occupied:
        queue = deque([occupied.pop()])
        size = 1
        while queue:
            x, y = queue.popleft()
            for dx, dy in (
                (-1, -1), (0, -1), (1, -1),
                (-1, 0), (1, 0),
                (-1, 1), (0, 1), (1, 1),
            ):
                point = (x + dx, y + dy)
                if point in occupied:
                    occupied.remove(point)
                    queue.append(point)
                    size += 1
        if size >= 50:
            sizes.append(size)
    return sorted(sizes, reverse=True)


class SolidCraftRuntimeTests(unittest.TestCase):
    """Exercise native engine behavior without any consumer code."""

    def test_dependencies(self) -> None:
        """Check required lightweight packages and excluded engines."""
        for module in ("PIL", "yaml"):
            self.assertIsNotNone(importlib.util.find_spec(module), module)
            importlib.import_module(module)
        for module in (
            "cad_verification", "trimesh", "scipy", "matplotlib",
            "pythonscad", "pybosl2", "cadquery",
        ):
            self.assertIsNone(importlib.util.find_spec(module), module)
        self.assertFalse(Path("/opt/build123d").exists())
        self.assertIsNone(which("cadcraft-cli"))

    def test_cli_version(self) -> None:
        """Check the executable reports the selected version."""
        self.assertIn(os.environ["SOLIDCRAFT_VERSION"], run_cli("--version").stdout)

    def test_command_registry(self) -> None:
        """Check the native Slot and dimensioned sketch commands are exposed."""
        result = subprocess.run(
            ["solidcraft-cli", "commands"],
            check=True,
            capture_output=True,
            text=True,
            timeout=120,
        )
        ids = {command.get("id") for command in json.loads(result.stdout)}
        required = {
            "sketch.slot.center_to_center",
            "sketch.slot.overall",
            "sketch.slot.center_point",
            "sketch.slot.arc_three_point",
            "sketch.slot.arc_center",
            "sketch.draw.dimensioned",
        }
        self.assertFalse(required - ids, sorted(required - ids))

    def test_slot_width(self) -> None:
        """Create a Slot whose width is driven by a named model parameter."""
        run_cli("run", str(FIXTURES / "slot_width.json"), "--quiet")

    def test_slot_length(self) -> None:
        """Create a dimensioned straight Slot with parameter-driven length."""
        run_cli("run", str(FIXTURES / "slot_length.json"), "--quiet")

    def test_expression_coordinates(self) -> None:
        """Change a parameter and check both fixed cap centers follow it."""
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "results.json"
            run_cli(
                "run", str(FIXTURES / "slot_expression.json"), "--results",
                "--json-out", str(output), "--quiet",
            )
            rows = read_results(output)
            for sketch, distance in ((rows[4], 30.0), (rows[6], 45.0)):
                self.assertEqual(sketch["dof"], 0, sketch)
                self.assertFalse(sketch["failing"], sketch)
                for expression, expected in (("-slot_x", -distance), ("slot_x", distance)):
                    matching = [
                        point for point in sketch["points"]
                        if point.get("fixed_by", {}).get("x") == expression
                    ]
                    self.assertEqual(len(matching), 1, (expression, matching))
                    point = matching[0]
                    self.assertTrue(point["fixed"], point)
                    self.assertTrue(
                        math.isclose(point["at"][0], expected, abs_tol=1e-6), point
                    )
                    self.assertTrue(math.isclose(point["at"][1], 0.0, abs_tol=1e-6), point)
                print(f"Expression-driven Slot: cap centres at +/-{distance:g} mm, dof 0")

    def test_invalid_coordinate(self) -> None:
        """Reject undefined parameter expressions with a useful error."""
        result = run_cli("run", str(FIXTURES / "slot_invalid.json"), "--quiet", check=False)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("undefined_slot_coordinate", result.stdout)

    def test_component_render(self) -> None:
        """Render two copied and rotated components without a stray Cylinder."""
        with tempfile.TemporaryDirectory() as directory:
            work = Path(directory)
            stage1, stage2, design = (work / name for name in ("first.sc", "copy.sc", "moved.sc"))
            created, copied = work / "created.json", work / "copied.json"
            run_cli(
                "run", str(FIXTURES / "component_create.json"), "--save", str(stage1),
                "--results", "--json-out", str(created), "--quiet",
            )
            first = read_results(created)[0]["occurrence"]
            run_cli(
                "run", str(FIXTURES / "component_copy.json"), "--in", str(stage1),
                "--save", str(stage2), "--results", "--json-out", str(copied), "--quiet",
            )
            second = read_results(copied)[0]["occurrence"]

            # Occurrence identifiers come from the engine, not from fixed fixtures.
            move = work / "move.json"
            write_commands(move, [
                {"command": "occurrence.move", "params": {
                    "occurrence": first, "translate": [-30, 0, 0], "axis": [1, 0, 0],
                    "angle": "90 deg", "move_grounded": True,
                }},
                {"command": "occurrence.move", "params": {
                    "occurrence": second, "translate": [30, 0, 0], "axis": [1, 0, 0],
                    "angle": "90 deg",
                }},
            ])
            run_cli("run", str(move), "--in", str(stage2), "--save", str(design), "--quiet")
            png = work / "render.png"
            camera = json.dumps({
                "target": [0, -1.75, 0], "yaw": -0.7853981633974483,
                "pitch": 0.5585053606381855, "roll": 0, "distance": 132, "fov": 0,
            })
            run_cli(
                "snapshot", str(design), "--out", str(png), "--width", "720",
                "--height", "540", "--camera", camera, "--no-grid", "--no-axes",
                "--transparent",
            )
            islands = foreground_islands(png)
            print(f"component Cylinder render islands: {islands}")
            self.assertEqual(len(islands), 2, f"Expected two visible objects, got {islands}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
