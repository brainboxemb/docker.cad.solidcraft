# Repository plan

## Current released state

Runtime **v0.3.9** is the latest immutable published runtime, released
2026-11-30. Its commit is `41c484c7e45933f7fe4cfda69fa7d9aa6a78629a`.
The authoritative tagged Build run [46388810925](https://github.com/brainboxemb/docker.cad.solidcraft/actions/runs/46388810925)
and main edge Build run 46384707354 completed successfully.

Use versions.env at the release tag for exact dependency pins.

## Candidate role boundary

- `cad-solidcraft`: lightweight SolidCraft role.
- `cad-reference`: independent PythonSCAD, pyBOSL2, CadQuery and build123d (CADCraft removed).
- `cad-mitcad`: isolated headless Mitcad AppImage with its pinned Ubuntu base.
- Consumers supply the verification library separately.

## Current work

Issue #42: qualify the next runtime, v0.3.10, with updated SolidCraft, Mitcad,
PythonSCAD and build123d pins in versions.env. Remove CADCraft from the
reference role as requested. Preserve CadQuery, pyBOSL2, base images and
remaining archive verification; retain existing engine smokes and require
CADCraft absence. Confirm no affected consumer requires the removed CLI.

Release gates (record evidence in #42):

1. Green PR build for the exact head; authorized merge.
2. Green main edge build for the exact merge commit.
3. Qualify affected Forge and CAD consumers against the exact candidate,
   including existing relevant native model and sheet-metal regressions and
   Mitcad geometry smokes, and PythonSCAD/build123d reference comparisons. Recheck Forge #73 behavior; do not assume it is fixed.
4. Request immutable release of that verified main commit.
5. Confirm tagged Build, GitHub Release and all three role images.

Keep existing tags immutable and downstream pins unchanged until explicit
consumer adoption. PR #28 remains separate historical smoke-hardening work.
