# Agent manual

Read AGENTS.md, user_manual.md and plan.md first. Use handoff.md as the entry point.

## Pull requests and merge

- Work on an issue branch and open a PR against main. Keep changes scoped.
- Read live PR metadata, required checks and reviews for the exact latest head SHA. Resolve conflicts or failures before merging.
- Use the GitHub merge API with the expected head SHA and a repository-permitted merge method, or the GitHub UI. Do not assume a `/merge` comment is supported: the repository has no local merge-command workflow. If policy or permissions prevent the API merge, report the exact blocker; never bypass protection.
- Confirm merged=true and record the actual merge commit SHA. Check main edge build for that exact SHA.
- Follow the consumer qualification and release gates in the user manual and plan. Dispatch the release only for the verified commit. Confirm the tagged build and publication; never reuse tags.

## Documentation

Keep user_manual.md for operator procedures, this file for agent execution, plan.md for current qualification work, handoff.md for resumption, and CHANGELOG.md for history. Avoid duplicating pins. Report verified results separately from pending work.
