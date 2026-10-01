# Agent instructions

Read [CONTEXT.md](./CONTEXT.md) for project vocabulary, then consult relevant records under [docs/adr](./docs/adr).

Focused operating skills live under `.agents/skills/`. The Matt Pocock skills dependency is pinned under `.agents/mattpocock/`.

Use `git-bbq validate` before persisting architecture projections. Git behavior is governed by `.githabits.yaml`.

The distributable plugin lives under `plugins/spit-roast/`. Keep repository governance, ADRs, and release notes at the root; do not copy the earlier market-analysis.md or repository-lessons-analysis.md reports into the package. The distributable package must remain skills-first: no MCP server, app reference, or lifecycle hook is part of v1.
