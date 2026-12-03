# Agent handoff

Continue work in brainboxemb/docker.cad.solidcraft. Read AGENTS.md,
docs/agent_manual.md, docs/user_manual.md and docs/plan.md.

Issue #44 tracks runtime v0.3.11 qualification. Inspect the live PR and
exact-head checks before merging. The previous runtime v0.3.10 tagged
Build 46865071177 passed and issue #42 is closed.

Follow all release gates in the plan and manuals. Keep pins in versions.env,
role boundaries intact, and release tags immutable. Do not update downstream
pins implicitly.
