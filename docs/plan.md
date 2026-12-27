# Repository plan

## Current released state

Runtime v0.3.16 (SolidCraft 0.74.0) is published. The immutable
[release](https://github.com/brainboxemb/docker.cad.solidcraft/releases/tag/v0.3.16)
and [tagged Build](https://github.com/brainboxemb/docker.cad.solidcraft/actions/runs/52065171773)
are verified; all three role builds and clean-pull smoke tests passed.
Use versions.env at the release tag for exact dependency pins.

The catalog candidate with the released SCPF v0.30.4 compiler logic passed
all 43 variants and 144 module tests. Historical bracket and rail failures
still reproduce on 0.74; the corrected models remain in use. Strict SCPF
candidate qualification passed 513 library tests and 334/335 CAD stages.
The sole known Slot Family saved-design deviation remains +0.106676 mm³
against the 0.02 mm³ target; the owner requested publication after disclosure.
See #58 and canonical SCPF #1038; the finding is not fixed.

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
