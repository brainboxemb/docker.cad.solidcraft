"""Check build123d using the interpreter in its isolated environment."""

import importlib.metadata
import os

import build123d


def main() -> None:
    """Fail if the installed build123d version differs from the configured pin."""
    expected = os.environ["BUILD123D_VERSION"]
    actual = importlib.metadata.version("build123d")
    if actual != expected:
        raise SystemExit(f"build123d: expected {expected}, got {actual}")


if __name__ == "__main__":
    main()
