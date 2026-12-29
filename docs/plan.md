# Repository plan

## Current released state

Runtime v0.3.19 (SolidCraft 0.77.0 and Mitcad 0.98.0) is published.
The [tagged Build](https://github.com/brainboxemb/docker.cad.solidcraft/actions/runs/52543333959)
passed clean-pull smoke tests for all three roles and published the GitHub release.
Use versions.env at the release tag for exact dependency pins.

The strict SCPF candidate reproduced the existing Slot Family saved-design
deviation of +0.106676 mm³ against the 0.02 mm³ target. The owner approved a
0.11 mm³ limit for this assertion on v0.3.19 / 0.77.0. Requalification
(52542316087) passed 515 Python tests and 335 CAD stages. The catalog candidate
(52541470972) passed all module tests and the full model build. The tagged
SolidCraft capture (52543782048) matched the preview for all 1,273 command
registry, Markdown and describe files. See #67 and SCPF #1038.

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
