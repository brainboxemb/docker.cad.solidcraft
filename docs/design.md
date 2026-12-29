# Design

## Docker images

The Dockerfile contains four build stages. The common stage is used by two
images and is not published separately.

| Build stage | Base image or stage | Software added |
| --- | --- | --- |
| common | Python 3.12 slim (Debian Bookworm) | System libraries, PyYAML |
| solidcraft | common | SolidCraft Linux x86_64 archive, Pillow |
| reference | common | PythonSCAD, pyBOSL2, CadQuery, build123d, Pillow, trimesh, scipy, matplotlib |
| mitcad | Ubuntu 24.04 | Mitcad Linux x86_64 AppImage, Python 3.12, PyYAML and required system libraries |

The versions and download information are defined in versions.env.
The build script passes these values to the Dockerfile.

### SolidCraft

The Dockerfile downloads the SolidCraft archive and the SHA256SUMS file from
the selected upstream release. It checks the archive before extracting it.

### Reference software

The reference image contains CAD libraries that can generate and compare
geometry independently of SolidCraft. build123d is installed in its own Python
virtual environment at `/opt/build123d`. This avoids dependency conflicts with
CadQuery. Use `/opt/build123d/bin/python` to run build123d.

### Mitcad

Mitcad uses a separate Ubuntu base image because its native program requires
newer system libraries than the shared Debian base provides.

The Dockerfile checks the AppImage against the SHA-256 value in versions.env
and extracts it during the build. The `mitcad-cli` shell script runs the
extracted program with offscreen Qt settings, so a desktop session is not needed.

### Shared conventions

Each image sets `CAD_RUNTIME_VERSION`, `CAD_RUNTIME_ROLE` and environment
variables for its CAD software versions. When run without arguments, the image
prints version information.

The CAD verification library and project models are not installed. Projects
provide their own code and verification library when running an image.
CADCraft is no longer installed in any of the images.

## Tests

The shell commands in runtime/bin are copied into the images. The Python tests
and their input files are stored in tests/integration.

| Image | Tests |
| --- | --- |
| SolidCraft | Check the CLI version, required commands and installed libraries. Test parameter-driven Slot width, length and coordinates. Reject undefined expressions. Render copied and rotated components. |
| Reference | Import the required CAD and geometry libraries, check their versions, test the separate build123d environment and check that unrelated software is absent. |
| Mitcad | Check the CLI version, AppImage extraction and installed libraries. Start the MCP server and read its command reference. |

The SolidCraft rendering test checks for exactly two substantial, disconnected
objects in the rendered image. An extra detached part causes the test to fail.

The tests run inside the image during the Docker build. GitHub Actions runs
them again after the image has been built. For published images, the second run
uses an image downloaded from the registry.

These tests check the installed software. CAD projects still need their own
tests to check their models and how they use the CAD software.

## GitHub Actions

Two workflows control builds and releases.

| Workflow | When it runs | What it does |
| --- | --- | --- |
| build.yml | Pull request affecting build files | Builds and tests all three images without pushing them. |
| build.yml | Build files change on main | Builds all three images, publishes the edge and commit-SHA tags, then pulls and tests the images. |
| build.yml | Version tag or manual run | Builds the selected Git ref. For a version tag, publishes the version and commit-SHA tags and creates the GitHub Release after the tests pass. |
| release.yml | Explicit release request | Checks the requested version and commit, creates the Git tag and starts build.yml on that tag. |

The release workflow checks that the commit is part of main, the requested
version matches RUNTIME_VERSION in versions.env, and the Git tag does not
already exist. The person requesting the release must check the PR build,
main build and affected CAD projects first. The workflow does not perform those
project checks itself.

Docker layers are not stored in the GitHub Actions cache. The published Docker
images are the build outputs used by other projects.

The [user manual](user_manual.md) contains the commands for these operations.
