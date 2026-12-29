"""Check installed reference engines and their Python environments."""

import importlib
import importlib.metadata
import importlib.util
import os
import subprocess
import unittest
from pathlib import Path
from shutil import which


class ReferenceRuntimeTests(unittest.TestCase):
    """Verify the independent geometry toolchain without consumer packages."""

    def test_imports(self) -> None:
        """Import each required module in the shared Python environment."""
        for name in (
            "cadquery", "matplotlib", "PIL", "pybosl2",
            "pythonscad", "scipy", "trimesh", "yaml",
        ):
            with self.subTest(module=name):
                importlib.import_module(name)

    def test_versions(self) -> None:
        """Compare installed distribution versions with the configured pins."""
        for distribution, variable in (
            ("cadquery", "CADQUERY_VERSION"),
            ("pythonscad", "PYTHONSCAD_VERSION"),
        ):
            with self.subTest(distribution=distribution):
                self.assertEqual(importlib.metadata.version(distribution), os.environ[variable])

    def test_build123d(self) -> None:
        """Import build123d in its separate interpreter and check its version."""
        # The separate test file runs inside the isolated build123d venv.
        subprocess.run(
            ["/opt/build123d/bin/python", str(Path(__file__).with_name("check_build123d.py"))],
            check=True,
            timeout=120,
        )

    def test_excluded_software(self) -> None:
        """Reject the verification library and native engines from other roles."""
        self.assertIsNone(importlib.util.find_spec("cad_verification"))
        for executable, directory in (
            ("solidcraft-cli", "/opt/solidcraft"),
            ("cadcraft-cli", "/opt/cadcraft"),
            ("mitcad-cli", "/opt/mitcad"),
        ):
            with self.subTest(executable=executable):
                self.assertIsNone(which(executable))
                self.assertFalse(Path(directory).exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
