#!/usr/bin/env bash
# Print Markdown release notes from the checked-out release's version pins.
# Usage: release-notes.sh <vX.Y.Z>; errors if the tag does not match versions.env.
set -euo pipefail

root="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
source "$root/versions.env"

if [[ "$#" != 1 || "$1" != "v$RUNTIME_VERSION" ]]; then
    echo "Usage: $0 v$RUNTIME_VERSION" >&2
    exit 2
fi
version="$1"
owner="${GITHUB_REPOSITORY_OWNER:-brainboxemb}"

cat <<EOF
# CAD runtime $version

All three images were built and tested from the matching repository tag.

| Image | Components |
| --- | --- |
| ghcr.io/$owner/cad-solidcraft:$version | SolidCraft $SOLIDCRAFT_VERSION |
| ghcr.io/$owner/cad-reference:$version | PythonSCAD $PYTHONSCAD_VERSION; CadQuery $CADQUERY_VERSION; build123d $BUILD123D_VERSION; pyBOSL2 $PYBOSL2_COMMIT |
| ghcr.io/$owner/cad-mitcad:$version | Mitcad $MITCAD_VERSION ($MITCAD_ARCH) |

## Build inputs

- SolidCraft/reference base: \`$PYTHON_IMAGE\`
- Mitcad base: \`$MITCAD_IMAGE\`
- Mitcad AppImage SHA-256: \`$MITCAD_APPIMAGE_SHA256\`
- PyYAML (SolidCraft/reference): $PYYAML_VERSION
- Pillow (SolidCraft/reference): $PILLOW_SPEC
- trimesh (reference): $TRIMESH_SPEC
- scipy (reference): $SCIPY_SPEC
- matplotlib (reference): $MATPLOTLIB_SPEC

Python dependency ranges are build constraints, not a fully locked package
inventory. The verification library is supplied separately by consumers.

See versions.env and CHANGELOG.md at tag $version.
EOF
