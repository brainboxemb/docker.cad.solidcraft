# Repository plan

## Current released state

Runtime v0.3.15 (SolidCraft 0.73.0) is published. The immutable
[release](https://github.com/brainboxemb/docker.cad.solidcraft/releases/tag/v0.3.15)
and [tagged Build](https://github.com/brainboxemb/docker.cad.solidcraft/actions/runs/51953352026)
are verified; all three role builds and clean-pull smoke tests passed.
Use versions.env at the release tag for exact dependency pins.

The catalog's existing SCPF v0.27.0 compiler passed all 43 model variants
and 144 module tests after the bracket and rail corrections. The strict
SCPF v0.30.3 candidate passed 334/335 CAD stages; the one known Slot Family
saved-design deviation remains +0.106676 mm³ against the 0.02 mm³ target.
Publication was explicitly requested after disclosure of that finding.
See #55 and canonical SCPF #1038; the finding is not fixed.

## Current role boundary

- `cad-solidcraft`: lightweight SolidCraft role.
- `cad-reference`: independent PythonSCAD, pyBOSL2, CadQuery and build123d (CADCraft removed).
- `cad-mitcad`: isolated headless Mitcad AppImage with its pinned Ubuntu base.
- Consumers supply the verification library separately.

## Current work

No runtime release is pending. Consumers adopt immutable tags explicitly.
SCPF maintenance adoption, independent reference publication and catalog
compiler compatibility are tracked in their owning repositories.

Keep existing tags immutable. Future upgrades must follow the release gates
in the agent and user manuals, including exact-head PR and main/edge builds,
affected consumer qualification, and verified tagged publication.
