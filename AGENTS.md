# Repository agent guidance

Persistent guidance for automated coding agents working in
`docker.cad.solidcraft`.

## Purpose

This repository owns the reusable Docker runtime for SolidCraft-based CAD
verification in the brainboxemb ecosystem.

The repository publishes role-specific toolchain/runtime packages, not a project-specific build system.
Consumer repositories decide which immutable runtime role they need and when to use it.

## Sources of truth

Use:

```text
versions.env                runtime release and dependency pins
Dockerfile                  runtime implementation
scripts/                    runtime diagnostics and smoke tests
CHANGELOG.md                released history
published image tag         immutable runtime release
```

Do not duplicate changing version pins in documentation.

## Release discipline

Use the same release-management pattern as `docker.scad-toolchain`:

1. changes are reviewed and tested on a branch/PR;
2. current `main` publishes/tests `:edge`;
3. `.github/workflows/release.yml` creates an immutable `vX.Y.Z` tag for
   an exact already-verified commit;
4. `.github/workflows/build.yml` is authoritative for building/testing and
   publishing the tagged image;
5. the tagged image and GitHub Release are immutable;
6. downstream consumers move to the new release explicitly.

Never rebuild an existing release tag with changed contents.

## Continuous release execution

For an authorized routine runtime upgrade, aim to complete the entire release
in a single uninterrupted agent run (up to approximately 30 minutes when the
execution environment permits). Do not stop merely because a PR is created or
a CI job is running. Monitor the exact candidate checks, investigate failures,
merge when authorized, verify main/edge, qualify affected consumers, request
the immutable release, and verify tagged publication. Use CI wait time for
independent qualification preparation and evidence/documentation work.

Report unexpected problems promptly, including the exact failing gate and
reproduction evidence. Resolve routine issues autonomously when safe; obtain
maintainer approval for new scope, unresolved failures or release exceptions.
Never bypass release gates or silently relax tests to finish within the time
budget. If the run must end, record exact pending checks and the next action
in the issue/handoff; distinguish a candidate from a published release.

## Runtime content

Stable libraries used on nearly every SolidCraft verification run may be
preinstalled for efficiency. Installing a released library in this runtime does
not transfer code ownership to this repository.

Role images must stay separated by responsibility. `cad-solidcraft` contains
SolidCraft plus its lightweight shared dependencies. `cad-reference` contains
PythonSCAD, pyBOSL2, CadQuery and build123d plus the heavy reference
stack. CADCraft is no longer included in any role. `cad-mitcad` contains the pinned Mitcad native runtime only plus the
common base dependencies needed to execute it. Do not add a tool to multiple
roles merely because an older monolithic image contained it.

## Cache policy

Do not use GitHub Actions cache transport for Docker layer persistence:

- no `actions/cache`;
- no Buildx `type=gha` cache import/export.

The published image itself is the reusable runtime artifact.

## Consumer boundary

Consumer repositories should depend only on the immutable role image they need,
for example:

```text
ghcr.io/brainboxemb/cad-solidcraft:v0.3.7
ghcr.io/brainboxemb/cad-reference:v0.3.7
ghcr.io/brainboxemb/cad-mitcad:v0.3.7
```

Consumers must not copy this repository's Dockerfile, version pins or release
logic.

## Operating procedure

Read `docs/agent_manual.md` for PR merge and release execution and `docs/handoff.md` when resuming work. `docs/user_manual.md` is the operator guide.
