# CAD Docker images

This repository builds three Docker images for running CAD software on Linux.
The images are used by CAD projects and their automated tests. They contain the
CAD programs and the libraries needed to run them, but not the project models
or the separate CAD verification library.

## Available images

| Docker image | Software | What it is used for |
| --- | --- | --- |
| `ghcr.io/brainboxemb/cad-solidcraft` | SolidCraft, Python, Pillow, PyYAML | Create CAD models and render images with SolidCraft. |
| `ghcr.io/brainboxemb/cad-reference` | PythonSCAD, pyBOSL2, CadQuery, build123d, Pillow, trimesh, scipy, matplotlib, PyYAML | Generate and compare geometry using independent CAD libraries. |
| `ghcr.io/brainboxemb/cad-mitcad` | Mitcad, Python, PyYAML | Run the Mitcad command-line interface and MCP server without a desktop session. |

All three images use the same Docker release number. This number is different
from the version of the CAD program installed in the image.

For example, Docker release v0.3.21 contains the following CAD versions:

| CAD software | Version |
| --- | --- |
| SolidCraft | 0.79.0 |
| Mitcad | 0.100.0 |
| PythonSCAD | 1.2.2 |
| CadQuery | 2.8.0 |
| build123d | 0.13.0 |

See [RELEASES.md](RELEASES.md) for all released versions, including the pyBOSL2
commit. The versions used for the next build are specified in
[versions.env](versions.env).

Check the consumer compatibility notes in RELEASES.md before upgrading an
existing CAD project. Use a versioned image for normal use. The `edge` tag is updated when a build
from the main branch is published. It is intended for testing changes before
a release.

## Quick start

Docker is required. The images run on Linux x86_64, including Docker Desktop
on Windows with Linux containers enabled.

Pull an image and display its installed software versions:

```sh
docker pull ghcr.io/brainboxemb/cad-solidcraft:v0.3.21
docker run --rm ghcr.io/brainboxemb/cad-solidcraft:v0.3.21
```

Run the CAD command-line programs directly:

```sh
docker run --rm ghcr.io/brainboxemb/cad-solidcraft:v0.3.21 solidcraft-cli --version
docker run --rm ghcr.io/brainboxemb/cad-mitcad:v0.3.21 mitcad-cli --help
```

For the reference image, run Python:

```sh
docker run --rm ghcr.io/brainboxemb/cad-reference:v0.3.21 python -c "import cadquery"
```

## Build and test

From the repository directory on Linux or WSL, run:

```sh
./scripts/build.sh solidcraft cad-solidcraft:local
docker run --rm cad-solidcraft:local test-cad-solidcraft-runtime
```

The build script reads the software versions from versions.env. Replace
`solidcraft` with `reference` or `mitcad` to build the other images. See the
[user manual](docs/user_manual.md) for the full commands and release procedure.

## Repository contents

| File or directory | Purpose |
| --- | --- |
| `Dockerfile` | Installs the software and runs the tests for each image. |
| `versions.env` | Lists software versions, base images and download checksums. |
| `runtime/bin/` | Shell commands installed inside the images. |
| `scripts/` | Commands for building images and generating release notes. |
| `tests/integration/` | Python tests and test files for the installed CAD software. |
| `.github/workflows/` | GitHub Actions build and release workflows. |

## Documentation

- [User manual](docs/user_manual.md): how to use, build, test and release the images.
- [Design](docs/design.md): how the images and CI workflows are implemented.
- [Requirements](docs/requirements.md): what the images and release process must support.
- [Agent manual](docs/agent_manual.md): instructions for automated coding agents.
- [Release history](RELEASES.md): software versions in each Docker release.
- [Changelog](CHANGELOG.md): changes made in each release.

Report problems and request changes in [GitHub Issues](https://github.com/brainboxemb/docker.cad.solidcraft/issues).
