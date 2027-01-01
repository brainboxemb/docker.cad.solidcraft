# User manual

## 1. Choose an image

Use cad-solidcraft for SolidCraft, cad-reference for the independent CAD
libraries, or cad-mitcad for Mitcad. Find the installed software versions in
[RELEASES.md](../RELEASES.md).

The following examples use Docker release v0.3.21. Use a published version
tag for normal work and edge only when testing an unreleased change.

## 2. Run an image

Install Docker with support for Linux x86_64 containers.

Run an image without arguments to display its version information:

```sh
docker run --rm ghcr.io/brainboxemb/cad-solidcraft:v0.3.21
docker run --rm ghcr.io/brainboxemb/cad-reference:v0.3.21
docker run --rm ghcr.io/brainboxemb/cad-mitcad:v0.3.21
```

To run a particular program, add its command after the image name:

```sh
docker run --rm ghcr.io/brainboxemb/cad-solidcraft:v0.3.21 solidcraft-cli --help
docker run --rm ghcr.io/brainboxemb/cad-mitcad:v0.3.21 mitcad-cli --help
docker run --rm ghcr.io/brainboxemb/cad-reference:v0.3.21 python -c "import cadquery"
```

Use the separate interpreter for build123d:

```sh
docker run --rm ghcr.io/brainboxemb/cad-reference:v0.3.21 \
  /opt/build123d/bin/python -c "import build123d"
```

To give the container access to project files, mount the project directory.
For example, from a Bash terminal:

```sh
docker run --rm -v "$PWD:/work" -w /work \
  ghcr.io/brainboxemb/cad-solidcraft:v0.3.21 solidcraft-cli --help
```

The `-v` option makes the current directory available inside the container.
The `-w` option sets the working directory. Files written to the mounted
directory remain available after the container exits.

If the project requires the CAD verification library, provide its released
Python wheel separately through the project's CI or runtime setup.

## 3. Build images locally

Use Linux or WSL with Bash and Docker Buildx. Run the following commands
from the repository root:

```sh
./scripts/build.sh solidcraft cad-solidcraft:local
./scripts/build.sh reference cad-reference:local
./scripts/build.sh mitcad cad-mitcad:local
```

The first argument selects a Dockerfile build stage. The second argument is
the name and tag of the resulting local image. The script reads versions.env
and uses the same build arguments as GitHub Actions.

The image is loaded into the local Docker installation. A download, checksum,
installation or test failure stops the build. The script does not publish images.

## 4. Run the integration tests

```sh
docker run --rm cad-solidcraft:local test-cad-solidcraft-runtime
docker run --rm cad-reference:local test-cad-reference-runtime
docker run --rm cad-mitcad:local test-cad-mitcad-runtime
```

Each command runs the Python integration tests installed in that image.
The output identifies the tests that passed or failed. A nonzero exit code
indicates a failure.

## 5. Publish a new Docker release

1. Set the new Docker version and any changed software versions in
   versions.env. Update CHANGELOG.md. For engine upgrades, check the upstream
   release files and checksums.
2. Open a pull request. Check that the build and tests pass for all three
   images at the latest PR commit, then merge after review.
3. Check that the build from the merged main commit has passed. Test affected
   CAD projects using images built from that commit. Record the results in
   the issue before publishing.
4. Start the Release workflow with the new version and the tested main commit.

For example, with an authenticated GitHub CLI in the repository directory:

```sh
gh workflow run release.yml --ref main \
  -f version=vX.Y.Z -f release_sha=COMMIT_SHA
```

Replace vX.Y.Z with the version in versions.env and COMMIT_SHA with the full
40-character SHA of the tested commit.

The repository owner can also create a branch named
`release-request/vX.Y.Z/COMMIT_SHA`. The workflow reads the version and commit
from the branch name and removes the branch when finished.

5. Check that the Build workflow on the new version tag succeeds. Verify
   the GitHub Release and all three published images. Update RELEASES.md
   with the released software versions.
6. Update other projects to use the new tag only when they are ready.

Do not reuse an existing release tag. If a release fails after the Git tag
has been created, inspect the failed run and the registry before attempting
recovery.

## 6. Troubleshooting

| Problem | What to check |
| --- | --- |
| Download or checksum failure | Check the selected upstream version, asset name and checksum. |
| Docker build failure | Open the failed job and find the failing Dockerfile command. |
| Integration test failure | Read the named Python test and its error output. |
| Missing image | Check whether the main or version-tag build published the requested tag. A successful PR build does not publish an image. |
