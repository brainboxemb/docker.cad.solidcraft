# CAD Docker runtimes

Build and publish reusable Linux containers for CAD model generation and verification. Each image contains one CAD toolchain; project code, models and the separately released verification library are supplied by the consumer.

## Available images

| Image (GHCR) | Contents | Use |
| --- | --- | --- |
| `ghcr.io/brainboxemb/cad-solidcraft` | SolidCraft CLI, Python, Pillow, PyYAML | Build and render SolidCraft models |
| `ghcr.io/brainboxemb/cad-reference` | PythonSCAD, pyBOSL2, CadQuery, build123d, Pillow, trimesh, scipy, matplotlib, PyYAML | Independent geometry checks |
| `ghcr.io/brainboxemb/cad-mitcad` | Mitcad CLI/MCP, Python, PyYAML | Headless Mitcad execution |

A single repository release publishes all three images with the same tag. The tag is the **Docker runtime version**, not the CAD engine version. Use a published `vX.Y.Z` tag for repeatable builds; `edge` is a moving development tag.

See [RELEASES.md](RELEASES.md) for the exact engine versions in each published release and [GitHub Releases](https://github.com/brainboxemb/docker.cad.solidcraft/releases) for available tags. The current build inputs are in [versions.env](versions.env).

## Quick start

For example, pull and inspect release v0.3.20:

```sh
docker pull ghcr.io/brainboxemb/cad-solidcraft:v0.3.20
docker run --rm ghcr.io/brainboxemb/cad-solidcraft:v0.3.20
docker run --rm ghcr.io/brainboxemb/cad-solidcraft:v0.3.20 solidcraft-cli --version
docker run --rm ghcr.io/brainboxemb/cad-reference:v0.3.20
docker run --rm ghcr.io/brainboxemb/cad-mitcad:v0.3.20 mitcad-cli --help
```

## Repository layout

| Path | Purpose |
| --- | --- |
| `Dockerfile` | Three image targets and the shared Python base |
| `versions.env` | Engine, base-image and dependency versions |
| `runtime/bin/` | Commands installed in the images |
| `tests/integration/` | Tests run against real installed CAD engines |
| `scripts/` | Local build and release utilities |
| `.github/workflows/` | CI build, test and release workflows |

## Documentation

- [User manual](docs/user_manual.md): pull, use, build, test and release images.
- [Design](docs/design.md): image contents, dependencies, tests and CI.
- [Agent manual](docs/agent_manual.md): development and review procedure.
- [Requirements](docs/requirements.md): supported behavior and release rules.
- [Changelog](CHANGELOG.md): changes by release.

Track new work and unresolved problems in [GitHub Issues](https://github.com/brainboxemb/docker.cad.solidcraft/issues).
