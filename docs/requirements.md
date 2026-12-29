# Requirements

## Purpose

This repository must build, test and publish Docker images containing CAD
software and the libraries needed to run it.

CAD projects must be able to select an image version independently of their
own model code and CAD verification library. The verification library must not
be installed in the Docker images.

## Image contents

| Image | Required software |
| --- | --- |
| cad-solidcraft | SolidCraft, PyYAML, Pillow and required system libraries |
| cad-reference | PythonSCAD, pyBOSL2, CadQuery, build123d, Pillow, trimesh, scipy, matplotlib, PyYAML and required system libraries |
| cad-mitcad | Mitcad extracted from the selected AppImage, Python 3.12, a headless CLI wrapper and required system libraries on the selected Ubuntu 24.04 base |

The SolidCraft image must not contain the reference CAD libraries, trimesh,
scipy, matplotlib or CADCraft. The reference image must not contain SolidCraft,
Mitcad or CADCraft. The Mitcad image must not contain SolidCraft, CADCraft or
the reference CAD and geometry libraries.

None of the images may contain `lib.py.cad.verification` (the Python package
`cad_verification`).

Mitcad must be extracted once during the build. The CLI must run without a
desktop session. Forge remains responsible for generating Mitcad commands,
mapping topology and testing project models.

## Software versions and releases

- One Docker release number must be used for all three images.
- RUNTIME_VERSION in versions.env defines the Docker release number.
- Release tags must use the format vX.Y.Z. Published version tags must not
  be overwritten.
- The edge tag must be used for published builds from main.
- When upgrading a CAD program, use the current stable upstream release
  available at the start of the work. Record the upstream tag and commit.
  Use an older version only if a reproducible problem prevents use of the
  current version. Document the reason in the issue.
- A change to installed CAD software, system libraries or image contents
  requires a new Docker release before distribution under a version tag.
  A change to a project's models or verification library alone must not
  require a Docker release.

## Build and publication

- Pull requests affecting the build must build and test all three images
  without publishing them.
- Build changes on main must publish and test all three edge images.
- Versioned releases must build, publish and test all three images from
  the specified Git tag.
- The release workflow must check the requested version and commit.
- Docker layers must not be stored in the GitHub Actions cache.

## Integration tests

### SolidCraft

The tests must check that:

- The CLI starts and reports the specified SolidCraft version.
- Required Slot and dimensioned sketch commands are available.
- Parameter-driven Slot width, length and coordinates work, and undefined
  coordinate expressions are rejected.
- A component containing a joined Cylinder can be copied, moved and rotated.
  The rendered image must contain exactly two substantial, disconnected
  objects, with no detached source or tool geometry (Forge #753).
- PyYAML and Pillow can be imported.
- The excluded packages and CADCraft CLI are absent.

### Reference

The tests must check that:

- PythonSCAD, pyBOSL2, CadQuery and build123d can be imported.
- PythonSCAD, CadQuery and build123d report the specified versions.
- Pillow, trimesh, scipy, matplotlib and PyYAML can be imported.
- The excluded CAD software and verification library are absent.

### Mitcad

The tests must check that:

- The CLI starts and reports the specified Mitcad version.
- The MCP server accepts the required protocol and returns its command
  reference with the required commands.
- The AppImage is extracted once and the excluded software is absent.

## Use by other projects

Projects must choose the published image and verification-library versions
separately. Updating one dependency must not force an update of the other.
