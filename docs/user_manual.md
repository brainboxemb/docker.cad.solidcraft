# User manual

## Use a released image

Choose one role from the [README](../README.md) and one published tag from
[RELEASES.md](../RELEASES.md). Use edge only for candidate testing.

```sh
docker run --rm ghcr.io/brainboxemb/cad-solidcraft:v0.3.20
docker run --rm -v "$PWD:/work" -w /work \
  ghcr.io/brainboxemb/cad-solidcraft:v0.3.20 solidcraft-cli --help
docker run --rm ghcr.io/brainboxemb/cad-mitcad:v0.3.20 mitcad-cli --help
docker run --rm ghcr.io/brainboxemb/cad-reference:v0.3.20 \
  /opt/build123d/bin/python -c 'import build123d; import importlib.metadata; print(importlib.metadata.version("build123d"))'
```

Mount inputs and output directories explicitly. Supply the released verification
wheel separately through consumer CAD-CI; it is not included in the images.

## Build and test locally

Run from the repository root on Linux or WSL with Docker Buildx and Bash.
The build script reads versions.env and passes the same arguments as CI.

```sh
./scripts/build.sh solidcraft cad-solidcraft:local
./scripts/build.sh reference cad-reference:local
./scripts/build.sh mitcad cad-mitcad:local

docker run --rm cad-solidcraft:local test-cad-solidcraft-runtime
docker run --rm cad-reference:local test-cad-reference-runtime
docker run --rm cad-mitcad:local test-cad-mitcad-runtime
```

All three builds target Linux x86_64. A failed download, checksum, install or
integration test fails the build.

## Publish a new version

1. Update versions.env and CHANGELOG.md in a PR. Verify the upstream release
   and checksums when changing engines.
2. Require all three image tests on the exact PR head. Merge only after review.
3. Verify the main commit and its edge build. Qualify affected consumers against
   that exact candidate; record results in the issue.
4. Dispatch Release with the declared version and exact qualified main SHA.

```sh
gh workflow run release.yml --ref main \
  -f version=vX.Y.Z -f release_sha=<40-character-commit-sha>
```

Alternatively, the repository owner can create a
release-request/vX.Y.Z/<40-character-sha> branch. The workflow validates the
request, tags the commit and dispatches Build; it then removes the request branch.

5. Confirm the tagged Build, GitHub Release and all three published images.
   Consumers adopt the new immutable tag explicitly.

Never reuse an existing release tag. If a release fails after the tag is created,
inspect the exact run and registry state before taking recovery action.

## Troubleshooting

Read the failing role job in GitHub Actions. Check upstream asset names and
checksums for download failures, and the named integration test for runtime
failures. A green PR does not prove that an image was published.
