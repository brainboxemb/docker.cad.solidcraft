# Repository plan

## Current released state

Runtime **v0.3.11** is the latest immutable published runtime, released
2026-12-03 at commit `0dd29d51b3719b00087893c3c183ed1771c134ea`.
[Release](https://github.com/brainboxemb/docker.cad.solidcraft/releases/tag/v0.3.11),
[main Build 47071836883](https://github.com/brainboxemb/docker.cad.solidcraft/actions/runs/47071836883)
and [tagged Build 47074528517](https://github.com/brainboxemb/docker.cad.solidcraft/actions/runs/47074528517)
are verified. Issue #44 is closed. All three role images passed build and
post-pull smoke tests. Use versions.env at the release tag for exact pins.

Released Forge v0.30.1 candidate qualification (Forge #1040,
run 47072715701) passed 334/335 stages, including all 203 geometry stages.
The sole native slot-family saved-design volume difference is unchanged from
v0.3.10 (0.106677 mm³ vs 0.02 mm³ tolerance). The maintainer explicitly
accepted this known finding for v0.3.11 publication; Forge #1038 remains open.
Do not relax tolerances or treat the finding as fixed.

## Current role boundary

- `cad-solidcraft`: lightweight SolidCraft role.
- `cad-reference`: independent PythonSCAD, pyBOSL2, CadQuery and build123d (CADCraft removed).
- `cad-mitcad`: isolated headless Mitcad AppImage with its pinned Ubuntu base.
- Consumers supply the verification library separately.

## Current work

No runtime release is pending. Consumers adopt immutable tags explicitly.
Compare representative Forge DEV qualification timings when adopting v0.3.11;
the upstream performance improvements are a motivation, not a proven
end-to-end speedup or a hard timing gate. PR #28 remains separate historical
smoke-hardening work.

Keep existing tags immutable. Future upgrades must follow the release gates
in the agent and user manuals, including exact-head PR and main/edge builds,
affected consumer qualification, and verified tagged publication.
