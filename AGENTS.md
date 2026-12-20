# Agent instructions

Read [CONTEXT.md](./CONTEXT.md) for project vocabulary, then consult relevant records under [docs/adr](./docs/adr).

Focused operating skills live under `plugins/spit-roast/skills/`.

Review architecture projections locally with explicit user approval. Git behavior follows the repository's own instructions.

The distributable plugin lives under `plugins/spit-roast/`. Keep repository governance, ADRs, and release notes at the root; do not copy the earlier market-analysis.md or repository-lessons-analysis.md reports into the package. The distributable package must remain skills-first: no MCP server, app reference, or lifecycle hook is part of v1.
