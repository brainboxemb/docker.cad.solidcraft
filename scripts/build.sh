#!/usr/bin/env bash
# Print the Docker build arguments or build one local Linux x86_64 image.
# Usage: build.sh --args | build.sh <solidcraft|reference|mitcad> <image:tag>
set -euo pipefail

root="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$root"
source versions.env

# Read variable names from the trusted configuration, then use their sourced
# values so quoted version ranges are passed without literal quote characters.
build_args() {
    local line name
    while IFS= read -r line || [[ -n "$line" ]]; do
        if [[ "$line" =~ ^([A-Z][A-Z0-9_]*)= ]]; then
            name="${BASH_REMATCH[1]}"
            printf '%s=%s\n' "$name" "${!name}"
        fi
    done < versions.env
}

if [[ "$#" == 1 && "$1" == "--args" ]]; then
    build_args
    exit 0
fi

if [[ "$#" != 2 || ! "$1" =~ ^(solidcraft|reference|mitcad)$ ]]; then
    echo "Usage: $0 --args | <solidcraft|reference|mitcad> <image:tag>" >&2
    exit 2
fi

role="$1"
image="$2"
args=()
while IFS= read -r arg; do
    args+=(--build-arg "$arg")
done < <(build_args)

docker buildx build --platform linux/amd64 --target "$role" --load \
    --provenance=false --tag "$image" "${args[@]}" .
