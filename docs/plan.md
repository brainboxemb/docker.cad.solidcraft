# Repository plan

## Current released state

Runtime **v0.3.10** is the latest immutable published runtime, at commit
`c7fb9c481a3c6534b551fd319500880b379e3689`. Tagged Build [46865071177](https://github.com/brainboxemb/docker.cad.solidcraft/actions/runs/46865071177)
completed successfully; issue #42 is closed. The maintainer accepted the
known slot-family saved-design volume difference for that release only;
canonical Forge #1038 remains open. Recheck it without relaxing tolerances.

Use versions.env at the release tag for exact dependency pins.

## Current role boundary

- `cad-solidcraft`: lightweight SolidCraft role.
- `cad-reference`: independent PythonSCAD, pyBOSL2, CadQuery and build123d (CADCraft removed).
- `cad-mitcad`: isolated headless Mitcad AppImage with its pinned Ubuntu base.
- Consumers supply the verification library separately.

## Current work

Issue #44: qualify runtime v0.3.11 with the SolidCraft upgrade specified in
versions.env. Preserve all other pins, archive checksum verification, role
boundaries and existing smoke tests. Upstream tag commit:
`c8cf30aafdb524964e11f46a48bc2ccd4009da0f`.

The upstream performance improvements avoid repeated geometry validation
following fillets, shells and offsets. Compare representative Forge DEV
qualification timings as diagnostics, not a hard wall-clock release gate.

Release gates (record evidence in #44):

1. Green PR build for the exact head; authorized merge.
2. Green main edge build for the exact merge commit.
3. Qualify released canonical Forge against the exact candidate commit-tagged
   images via a temporary evidence-only PR with full model/library coverage.
   Recheck native slot-family (#1038), sheet-metal (#73), and fillet followed by
   hole/pocket/chamfer. Do not assume known findings are fixed or accepted for
   this release. As agreed in #42, Forge DEV and CAD catalog adopt immutable
   tags after publication; compare Forge DEV timings at that point.
4. Request immutable release of that verified main commit.
5. Confirm tagged Build, GitHub Release and all three role images.

Keep existing tags immutable and downstream pins unchanged until explicit
consumer adoption. PR #28 remains separate historical smoke-hardening work.
