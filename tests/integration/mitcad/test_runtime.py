"""Verify the extracted Mitcad installation and its headless MCP server."""

import importlib.util
import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from shutil import which
from typing import Any


class McpClient:
    """Send newline-delimited JSON-RPC requests over the Mitcad CLI pipes."""

    def __init__(self, process: subprocess.Popen[str]) -> None:
        """Use an already running process with text-mode stdin and stdout."""
        self.process = process
        self.next_id = 0

    def send(self, message: dict[str, Any]) -> None:
        """Write and flush one JSON-RPC message to the server."""
        if self.process.stdin is None:
            raise RuntimeError("Mitcad MCP stdin is unavailable")
        self.process.stdin.write(json.dumps(message, separators=(",", ":")) + "\n")
        self.process.stdin.flush()

    def request(self, method: str, params: dict[str, Any]) -> dict[str, Any]:
        """Return the matching result or raise RuntimeError for a bad response."""
        self.next_id += 1
        self.send({
            "jsonrpc": "2.0", "id": self.next_id, "method": method, "params": params,
        })
        if self.process.stdout is None:
            raise RuntimeError("Mitcad MCP stdout is unavailable")
        line = self.process.stdout.readline()
        if not line:
            raise RuntimeError("Mitcad MCP closed before reply")
        reply = json.loads(line)
        if reply.get("id") != self.next_id:
            raise RuntimeError(f"Mitcad MCP response id mismatch: {reply}")
        if "error" in reply:
            raise RuntimeError(f"Mitcad MCP {method} failed: {reply['error']}")
        return reply["result"]


class MitcadRuntimeTests(unittest.TestCase):
    """Check Mitcad packaging, version, dependencies and native MCP access."""

    def test_version(self) -> None:
        """Check the CLI reports the configured Mitcad version."""
        result = subprocess.run(
            ["mitcad-cli", "--version"], check=True, capture_output=True, text=True, timeout=120,
        )
        print(result.stdout)
        self.assertIn(os.environ["MITCAD_VERSION"], result.stdout)

    def test_extracted_installation(self) -> None:
        """Ensure the AppImage is extracted once rather than unpacked on startup."""
        self.assertTrue(os.access("/opt/mitcad/AppRun", os.X_OK))
        self.assertFalse(list(Path("/tmp").glob("appimage_extracted_*")))
        self.assertFalse(Path("/opt/mitcad/Mitcad.AppImage").exists())

    def test_excluded_software(self) -> None:
        """Reject native and Python tools belonging to the other image roles."""
        for executable in ("solidcraft-cli", "cadcraft-cli"):
            self.assertIsNone(which(executable), executable)
        for name in (
            "cad_verification", "cadquery", "build123d", "pythonscad", "pybosl2",
            "trimesh", "scipy", "matplotlib",
        ):
            self.assertIsNone(importlib.util.find_spec(name), name)

    def test_mcp_command_reference(self) -> None:
        """Initialize MCP and verify its native command reference is available."""
        with tempfile.TemporaryDirectory(prefix="mitcad-runtime-smoke-") as workspace:
            # Leave stderr visible in CI; a full stderr pipe can block the server.
            with subprocess.Popen(
                ["mitcad-cli", "mcp", "--workspace", workspace],
                stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, encoding="utf-8",
            ) as process:
                client = McpClient(process)
                try:
                    initialized = client.request("initialize", {
                        "protocolVersion": "2025-11-25",
                        "capabilities": {},
                        "clientInfo": {"name": "cad-mitcad-runtime-smoke", "version": "1"},
                    })
                    self.assertEqual(initialized.get("protocolVersion"), "2025-11-25")
                    client.send({"jsonrpc": "2.0", "method": "notifications/initialized"})
                    resource = client.request(
                        "resources/read", {"uri": "mitcad://reference/commands"},
                    )
                    contents = resource.get("contents")
                    self.assertIsInstance(contents, list)
                    self.assertTrue(contents, "Mitcad command reference is empty")
                    self.assertIsInstance(contents[0], dict)
                    text = contents[0].get("text")
                    self.assertIsInstance(text, str)
                    self.assertIn("add_feature", text)
                    self.assertIn("add_parameter", text)
                finally:
                    if process.stdin is not None:
                        process.stdin.close()
                    try:
                        process.wait(timeout=10)
                    except subprocess.TimeoutExpired:
                        process.kill()
                        process.wait(timeout=10)


if __name__ == "__main__":
    unittest.main(verbosity=2)
