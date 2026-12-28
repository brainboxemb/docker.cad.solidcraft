# Repository plan

## Current released state

Runtime v0.3.17 (SolidCraft 0.75.0) is published. The immutable
[release](https://github.com/brainboxemb/docker.cad.solidcraft/releases/tag/v0.3.17)
and [tagged Build](https://github.com/brainboxemb/docker.cad.solidcraft/actions/runs/52282910010)
are verified; all three role builds and clean-pull smoke tests passed.
Use versions.env at the release tag for exact dependency pins.

The corrected SCPF candidate passed 515 library tests and all 335 CAD
stages (52143680295). The catalog candidate passed all 144 module tests
and 43 model variants (52141191256). The owner approved the exact-pair
Slot Family exception and two drawing image updates for intentional
upstream material/mass presentation. The strict saved-design deviation
remains +0.106676 mm³ against the 0.02 mm³ target; see SCPF #1038.
Historical bracket and rail failures still reproduce; retain the fixes.
See #61 for qualification and release evidence.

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
