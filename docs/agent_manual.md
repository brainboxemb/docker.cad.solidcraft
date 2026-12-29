# Agent manual

## Changes

- Read the issue, README, design and requirements. Confirm the scope and current
  released version before editing.
- Use an issue branch and PR against main. Keep version pins in versions.env.
- Prefer the current stable upstream CAD engine when upgrading; record the
  upstream tag, asset and checksum. Older versions require a documented,
  reproducible incompatibility.
- Preserve public image names, commands, role boundaries and existing test
  coverage. Do not silently relax tolerances or skip checks.
- Keep Python 3.12 code PEP 8 compliant, with typed interfaces and concise
  docstrings explaining inputs, results and errors. Keep test fixtures separate
  from source. Use clear CI step names and explain non-obvious commands.
- Update the changelog and relevant manuals when behavior changes. Keep
  temporary work and qualification results in the issue rather than a plan
  or handoff file.

## Verification and release

Run local checks where available and inspect exact-head CI results for every
role. Resolve failures and review comments before merging. Use the permitted
GitHub merge method with the expected head SHA; this repository does not
implement a /merge command.

Verify main/edge and affected consumers before requesting an immutable release.
Follow the [user manual](user_manual.md) for the release procedure.
Confirm the final tagged build and publication; update the release overview from
the exact tag. Never overwrite an existing release or update downstream pins
without authorization.

For an authorized upgrade, continue through the requested gates as far as
possible. Record exact run links, failures and remaining work in the issue.
Distinguish a built candidate from a published release and do not claim tests
have passed without evidence.
