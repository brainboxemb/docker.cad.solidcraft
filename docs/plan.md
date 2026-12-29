# Repository plan

## Current released state

Runtime v0.3.18 (SolidCraft 0.76.0 and Mitcad 0.98.0) is published. The immutable
[release](https://github.com/brainboxemb/docker.cad.solidcraft/releases/tag/v0.3.18)
and [tagged Build](https://github.com/brainboxemb/docker.cad.solidcraft/actions/runs/52512405461)
are verified; all three role builds and clean-pull smoke tests passed.
Use versions.env at the release tag for exact dependency pins.

The approved SCPF candidate passed 515 library tests and all 335 CAD
stages (52511692611). The catalog candidate passed 144 module tests
and all 43 model variants (52507656399). Both native reference captures
(52513004975) match their independently captured candidate data.
The owner approved the existing exact-pair Slot Family exception for
0.3.18 / 0.76.0 only; the strict saved-design deviation remains
+0.106676 mm³ against the 0.02 mm³ target; see SCPF #1038.
Historical bracket and rail failures still reproduce; retain the fixes.
See #64 for qualification and release evidence.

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
