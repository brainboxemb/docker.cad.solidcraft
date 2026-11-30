# CAD runtime user manual

## Choose a runtime

Use one role per job. Select an immutable published vX.Y.Z tag from the repository Releases page; use edge only for candidate qualification.

| Image | Purpose |
| --- | --- |
| ghcr.io/brainboxemb/cad-solidcraft | SolidCraft model and visual verification |
| ghcr.io/brainboxemb/cad-reference | Independent CAD engines and geometry verification |
| ghcr.io/brainboxemb/cad-mitcad | Headless native Mitcad CLI |

## Pull and inspect

Replace vX.Y.Z with the published release selected by your consumer.

```sh
docker pull ghcr.io/brainboxemb/cad-solidcraft:vX.Y.Z
docker run --rm --entrypoint env ghcr.io/brainboxemb/cad-solidcraft:vX.Y.Z
docker run --rm --entrypoint solidcraft ghcr.io/brainboxemb/cad-solidcraft:vX.Y.Z --version
docker run --rm --entrypoint mitcad-cli ghcr.io/brainboxemb/cad-mitcad:vX.Y.Z --help
```

Mount model inputs and output directories explicitly. Supply the released verification wheel separately through consumer CAD-CI; it is not embedded in any image.

## Upgrade and release

1. Open an issue and branch; update engine pins and runtime version in versions.env. Obtain upstream checksums for changed archives.
2. Update CHANGELOG.md and open a PR. Require all runtime role smoke tests to pass.
3. In the GitHub PR, check that the latest commit has passed required checks, reviews are satisfied and there are no conflicts. Use the enabled GitHub Merge pull request control (or the permitted squash option if repository settings require it). Confirm the merge. Verify the exact main commit and its edge build. A `/merge` comment is not a documented merge mechanism in this repository.
4. Qualify affected consumers against the exact candidate before immutable publication; record evidence in the issue.
5. Dispatch Release with version and release_sha, or use the documented release-request/vX.Y.Z/<sha> branch mechanism. The release workflow tags the exact commit and dispatches Build.
6. Verify tagged Build success, GitHub Release and all three published images. Consumers adopt explicitly.

Never reuse an immutable release tag. Do not bypass checks or disable checksum verification.

## Troubleshooting

Inspect Actions jobs for the exact commit. For checksum errors verify upstream asset identity; for CLI errors inspect the role smoke. For a stalled merge inspect PR checks, reviews and repository rules before selecting an authorized merge mechanism. A green PR build alone is not proof of publication.

See [design](design.md), [plan](plan.md) and [handoff](handoff.md).
