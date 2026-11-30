# Agent handoff

Continue work in brainboxemb/docker.cad.solidcraft. Read AGENTS.md, docs/user_manual.md and docs/plan.md before making changes.

This repository owns role-specific runtime images, not consumer CAD builds or verification libraries. Keep pins in versions.env, role boundaries intact, and release tags immutable.

## Resume

Issue #39 and PR #40 track the next runtime upgrade. Inspect their live state and Actions results before acting; do not assume a merge or release happened. The engine-pin and changelog commits passed PR CI before documentation was added. A /merge comment did not produce a confirmed merge at the last check. Investigate the authorized merge mechanism rather than repeatedly posting comments.

Follow the user manual's release gates, including affected consumer qualification, then verify the exact main commit and tagged publication. Do not update downstream pins implicitly.

Keep the plan as the current work/qualification source, the changelog as release history, and this handoff as the entry point, not a duplicate log.
