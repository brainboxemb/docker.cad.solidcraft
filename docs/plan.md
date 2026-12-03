# Repository plan

## Current released state

Runtime **v0.3.10** is the latest immutable published runtime, at commit
`c7fb9c481a3c6534b551fd319500880b379e3689`. Tagged Build [46865071177](https://github.com/brainboxemb/docker.cad.solidcraft/actions/runs/46865071177)
completed successfully; issue #42 is closed.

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
3. Qualify affected Forge and CAD consumers against the exact candidate,
   including native model and sheet-metal regressions, fillet followed by
   hole/pocket/chamfer, and current Forge DEV qualification. Recheck Forge #73
   behavior; do not assume it is fixed.
4. Request immutable release of that verified main commit.
5. Confirm tagged Build, GitHub Release and all three role images.

Keep existing tags immutable and downstream pins unchanged until explicit
consumer adoption. PR #28 remains separate historical smoke-hardening work.
