"""Check build123d using the interpreter in its isolated environment."""

import importlib
import importlib.metadata
import os


def main() -> None:
    """Fail if the installed build123d version differs from the configured pin."""
    importlib.import_module("build123d")
    expected = os.environ["BUILD123D_VERSION"]
    actual = importlib.metadata.version("build123d")
    if actual != expected:
        raise SystemExit(f"build123d: expected {expected}, got {actual}")


if __name__ == "__main__":
    main()
