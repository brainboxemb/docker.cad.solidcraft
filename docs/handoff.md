# Agent handoff

Continue work in brainboxemb/docker.cad.solidcraft. Read AGENTS.md,
docs/agent_manual.md, docs/user_manual.md and docs/plan.md.

Issue #42 / PR #43 track runtime v0.3.10 qualification, including reference
engine upgrades and CADCraft removal. Inspect its live PR, checks,
and release evidence. Do not assume a merge or release happened. The previous
runtime v0.3.9 has been published and its tagged Build passed.

Follow all release gates in the plan and manuals. Keep pins in versions.env,
role boundaries intact, and release tags immutable. Do not update downstream
pins implicitly.
