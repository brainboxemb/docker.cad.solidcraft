# Agent manual

## Make a change

1. Read the issue and the [design](design.md) and
   [requirements](requirements.md). Check the current release and the requested
   changes.
2. Create a branch for the issue. Open a pull request against main.
3. Keep software versions in versions.env. For a CAD upgrade, record the
   upstream release, commit, asset and checksum. If the current stable version
   cannot be used, explain the reproducible problem in the issue.
4. Keep public image names and commands working. Keep the existing tests and
   download checks unless the user approves a change to the requirements.
5. Update the documentation and changelog where needed.

## Code and documentation

Write Python 3.12 code that follows PEP 8. Add type hints and docstrings that
explain the inputs, return values and errors of functions. Use comments to
explain why non-obvious code is needed, rather than repeat the code.

Keep JSON test files separate from the Python tests. Give CI steps clear names.
Use short, direct English sentences in the manuals. Explain what commands do
and what files they read or produce.

## Check and merge

Run the available local checks. Inspect the GitHub Actions results for the
latest PR commit. For changes affecting the images, all three builds and test
suites must pass. Fix failures and address review comments before merging.
Do not skip checks or increase test tolerances without approval.

Use the repository's permitted merge method and check that the PR head has not
changed since testing. This repository does not support a /merge comment.

## Release

Follow the [user manual](user_manual.md) for the release commands. Before
requesting a version tag, check the build from main and test affected CAD
projects against images from that commit.

Check the final tagged build and the published images. Update RELEASES.md from
versions.env at the released tag. Do not overwrite released tags or change
versions in other repositories without approval.

For an approved upgrade, complete the requested steps where possible rather than
stopping at the PR. Record the exact commit, test run links, failures and any
remaining work in the issue. Report whether an image was built, tested or
published; these are separate steps. Do not report a passing test without
checking its result.
