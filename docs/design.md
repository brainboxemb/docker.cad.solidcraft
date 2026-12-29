# Design

## Purpose

This repository supplies Docker images containing CAD engines and their runtime
dependencies. Consumers supply their models and verification library separately.
Updating a model or the verification library does not require rebuilding an
engine image.

## Image construction

One multi-stage Dockerfile shares the Python base without publishing a fourth
image.

| Target | Base | Installed software |
| --- | --- | --- |
| common (internal) | Pinned Python 3.12 slim Bookworm | System libraries, PyYAML |
| solidcraft | common | SolidCraft Linux x86_64 archive, Pillow |
| reference | common | PythonSCAD, pyBOSL2, CadQuery, build123d, Pillow, trimesh, scipy, matplotlib |
| mitcad | Pinned Ubuntu 24.04 | Mitcad Linux x86_64 AppImage, Python 3.12, PyYAML, Qt/runtime libraries |

SolidCraft checks its archive against the upstream SHA256SUMS file. Mitcad checks
its AppImage against the SHA-256 in versions.env and extracts it once during the
build. The CLI wrapper starts the extracted program with offscreen Qt settings.
Ubuntu is needed for the newer native Mitcad ABI. build123d uses its own virtual
environment to avoid dependency conflicts with CadQuery.

Each image exposes CAD_RUNTIME_VERSION, CAD_RUNTIME_ROLE and its engine version
variables. Its default command prints those versions. No image installs
cad_verification; CADCraft is no longer included.

## Source layout and tests

The runtime/bin directory contains the commands installed into the image.
The tests/integration directory contains the corresponding tests and their
fixtures. Each public test-cad-*-runtime command runs its role's integration
suite. The Dockerfile runs the suite during construction; CI runs it again
against the finished image, including a registry pull for published images.

| Suite | Coverage |
| --- | --- |
| SolidCraft | CLI version, required commands, dependency isolation, native Slot width and length, expression-driven coordinates and invalid expressions, copied/rotated component rendering |
| Reference | Import and version checks, isolated build123d interpreter, dependency isolation |
| Mitcad | CLI version, extracted installation, dependency isolation, MCP initialization and command reference |

The component rendering test requires two substantial visible objects and rejects
detached source/tool geometry. The suite does not replace consumer-specific model
qualification.

## CI

| Workflow | Trigger | Result |
| --- | --- | --- |
| build.yml | Runtime PR | Builds and tests all three roles locally on the runner; no push |
| build.yml | Runtime change on main | Builds all roles, pushes edge and SHA tags, pulls and tests them |
| build.yml | Version tag or manual dispatch | Builds the selected ref; a version tag publishes the matching version and SHA tags |
| release.yml | Explicit version and commit request | Validates the request, creates the version tag, dispatches Build on that tag |

The Build workflow publishes the GitHub Release only after all three role jobs
pass. It checks that a version tag matches RUNTIME_VERSION. Release accepts an
exact commit SHA and rejects an existing Git tag. Prior PR, main/edge and
consumer qualification are operator release gates; they must be verified before
requesting a tag.

See the [user manual](user_manual.md) for commands. No GitHub Actions Docker layer
cache is used. Published images are the reusable build artifacts.
