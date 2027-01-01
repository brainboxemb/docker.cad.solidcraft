# Changelog

## v0.3.21

### Changed

- Separate installed runtime commands, Python integration tests and JSON fixtures.
- Share local and CI build arguments; include component versions in release notes.
- Clarify image contents, release history and build/test procedures.
- Upgrade SolidCraft to 0.79.0 and Mitcad to 0.100.0.
- Pin the upstream Mitcad Linux x86_64 AppImage checksum. Retain the SolidCraft
  archive checksum check, reference engine pins, image names and runtime commands.

## v0.3.20

### Changed

- Store Mitcad extracted, and only once. The image held the AppImage and also a copy that
  the smoke test extracted in `/tmp` during the build. Mitcad no longer unpacks itself when
  it starts.
- Remove `/opt/mitcad/Mitcad.AppImage`; use `mitcad-cli`. All version pins stay the same.

## v0.3.19

### Changed

- Upgrade SolidCraft to 0.77.0. Mitcad and the reference engines remain unchanged.

## v0.3.18

### Changed

- Upgrade SolidCraft to 0.76.0 and Mitcad to 0.98.0 for candidate qualification.
- Pin the upstream Mitcad Linux x86_64 AppImage SHA-256.
- Preserve reference engine pins, archive verification, role boundaries and runtime smoke tests.

## v0.3.17

### Changed

- Upgrade SolidCraft to 0.75.0 for candidate qualification.
- Preserve all other dependency pins, role boundaries and runtime smoke tests.

## v0.3.16

### Changed

- Upgrade SolidCraft to 0.74.0 for candidate qualification.
- Preserve all other dependency pins, role boundaries and runtime smoke tests.

## v0.3.15

### Changed

- Upgrade SolidCraft to 0.73.0 for candidate qualification.
- Preserve all other dependency pins, role boundaries and runtime smoke tests.

## v0.3.14

### Changed

- Upgrade SolidCraft to 0.61.0, including upstream assembly, pattern and STEP export performance improvements.
- Upgrade Mitcad to 0.86.0 and pin the upstream Linux x86_64 AppImage SHA-256.
- Preserve archive checksum validation, reference engine pins, role boundaries and runtime smoke tests.

## v0.3.13

### Changed

- Upgrade SolidCraft to 0.57.0 and Mitcad to 0.83.0.
- Pin the upstream Mitcad x86_64 AppImage SHA-256; retain SolidCraft archive checksum validation.
- Preserve reference engine pins, role boundaries and runtime smoke tests.

## v0.3.12

### Changed

- Upgrade SolidCraft to 0.56.0 and Mitcad to 0.82.0.
- Pin the upstream Mitcad x86_64 AppImage SHA-256 and retain SolidCraft archive checksum validation.
- Preserve reference engine pins, role boundaries and runtime smoke tests.

## v0.3.11

### Changed

- Upgrade SolidCraft to 0.54.1, including 0.54 performance improvements for features following fillets, shells and offsets.
- Preserve all other dependency pins, role boundaries, archive verification and runtime smokes.

### Known finding

- Released Forge v0.30.1 qualification passed 334/335 stages; the sole native
  slot-family saved-design volume deviation remains identical to v0.3.10.
  Maintainer accepted it for publication in #44; Forge #1038 remains open.

## v0.3.10

### Changed

- Upgrade SolidCraft to 0.53.0 and Mitcad to 0.79.0.
- Pin the upstream Mitcad x86_64 AppImage SHA-256; retain SolidCraft archive checksum validation.
- Upgrade PythonSCAD to 1.2.2 and build123d to 0.13.0 in the reference role.
- Keep CadQuery, pyBOSL2, base images and shared dependency pins unchanged.
- Require exact installed PythonSCAD and build123d versions in the reference smoke.

### Removed

- Remove CADCraft from the reference role, including its archive, checksum pin,
  build arguments and diagnostics. Require its absence in runtime smokes.

## v0.3.9

### Changed

- Upgrade SolidCraft to 0.52.0 and Mitcad to 0.77.0.
- Pin the new Mitcad x86_64 AppImage SHA-256 from upstream release metadata.
- Preserve reference engine pins and existing runtime smoke tests.

## v0.3.8

### Changed

- Upgrade only the `cad-solidcraft` engine from SolidCraft 0.49.0 to current
  stable 0.50.0.
- Keep the `cad-reference` engine/library pins and the `cad-mitcad`
  0.70.0 runtime unchanged.
- Retain all v0.3.7 runtime smokes and role-boundary checks before consumer
  qualification.
- Record Forge #73 as a known unchanged SolidCraft engine behavior: 0.50.0
  still requires save/reopen of a freshly created contour-flange body before
  the retained broad-face recess succeeds. Do not add a runtime workaround.

## v0.3.7

### Added

- Add isolated `cad-mitcad` runtime role pinned to Mitcad 0.70.0.
- Pin the exact x86_64 AppImage digest and expose `mitcad-cli` through the
  accepted headless AppImage/Qt wrapper.
- Add exact-version, MCP command-reference and negative role-boundary smokes.

### Changed

- One runtime release now builds three role images while keeping
  `cad-solidcraft` and `cad-reference` contents unchanged.

## v0.3.6

### Changed

- Upgrade the SolidCraft runtime from 0.48.1 to current stable 0.49.0.
- Keep both existing runtime roles and all independent reference-engine pins
  unchanged.
- Retain every v0.3.5 SolidCraft owner smoke, including native Slot contracts
  and the component-local joined-Cylinder render regression.
- Accept Forge's retained sheet-metal regressions and the active Mounting Rail
  M8 / Simple MFT consumer before publishing the immutable runtime.
- Treat 0.49.0's large-sketch, parameter-edit and large-design performance
  improvements as a deliberate reason for this current-stable upgrade; do not
  make noisy wall-clock measurements a release gate.

## v0.3.5

### Changed

- Upgrade the SolidCraft candidate from 0.45.0 to current stable 0.48.1.
- Keep both runtime roles and all independent reference-engine pins unchanged.
- Add a direct component-local joined-Cylinder render smoke for Forge #753 /
  product-CAD #388: two rotated placed occurrences must render as exactly two
  disconnected visible objects with no stale source/tool Cylinder at the
  component-definition origin.
- Retain all existing runtime composition, native Slot and negative role-boundary
  smokes before consumer adoption.


## v0.3.4

### Changed

- Upgrade the active SolidCraft runtime target from the superseded 0.43.0
  baseline to current stable 0.45.0.
- Keep all independent reference-engine pins unchanged.
- Qualify the exact 0.45.0 CLI plus Forge-relevant native Slot contracts in the
  runtime smoke before consumer adoption.
- Define current-stable-first engine selection; older pins now require a
  documented reproducible incompatibility with current stable.

## v0.3.3

### Changed

- Upgrade SolidCraft from 0.42.0 to 0.43.0 in the `cad-solidcraft` role.
- Keep all independent reference-engine pins unchanged.
- Strengthen the SolidCraft smoke to require the exact pinned CLI version.
- Add a native parameter-driven Slot-width replay smoke for upstream
  SolidCraft issue #15857.

## v0.3.2

### Changed

- Add CADCraft 0.20.1 to the heavy `cad-reference` role.
- Pin and verify the CADCraft release archive SHA-256 during image build.
- Expose `cadcraft-cli` on PATH and report its exact runtime version.
- Keep `cad-solidcraft` unchanged and free of CADCraft.
- Preserve all existing SolidCraft, PythonSCAD, pyBOSL2, CadQuery and build123d
  versions from v0.3.1.


## v0.3.1

### Changed

- Remove `lib.py.cad.verification` from both runtime images.
- Remove verification version/commit metadata from the runtime release.
- Consumers now supply the exact released verification package separately at
  execution time.
- Require both role smoke tests to prove that `cad_verification` is absent.
- Preserve all SolidCraft and independent reference-engine versions from
  v0.3.0.

## v0.3.0

### Changed

- Pin released `lib.py.cad.verification` 0.10.1 with lazy optional public
  imports.
- Install the verification distribution with `--no-deps` and make runtime
  dependencies explicit per role.
- Remove trimesh, scipy and matplotlib from `cad-solidcraft`.
- Keep PyYAML and Pillow in `cad-solidcraft` for normal model/visual
  verification.
- Keep the existing geometry/matplotlib and independent reference stack in
  `cad-reference`.
- Strengthen the SolidCraft smoke test to prove the public SolidCraft API does
  not eagerly load geometry/visual modules and that the heavy geometry stack is
  absent.


## v0.2.0

### Changed

- Split the monolithic runtime into two role-specific immutable images.
- `cad-solidcraft` now contains only SolidCraft plus shared CAD verification
  dependencies needed by normal model/visual verification.
- Added `cad-reference` for PythonSCAD, pyBOSL2, CadQuery and build123d.
- Removed CADCraft from the v0.2.0 role images because no current consumer
  dependency requires it.
- Added independent positive/negative smoke tests for both runtime roles.
- Build/release CI now builds, publishes and clean-pull measures both role
  images under one SemVer release.

## v0.1.0

### Added

- Initial released SolidCraft CAD runtime moved out of
  `lib.py.solidcraft.forge`.
- SolidCraft 0.42.0 runtime.
- CADCraft and independent CAD reference tooling.
- Released `lib.py.cad.verfication` 0.10.0.
- PythonSCAD, pyBOSL2, CadQuery and isolated build123d support.
- Internal runtime diagnostics and smoke test.
- Permanent SemVer release management matching the
  `docker.scad-toolchain` release pattern.
