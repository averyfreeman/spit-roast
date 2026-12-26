# Agent instructions

Read [CONTEXT.md](./CONTEXT.md) for project vocabulary, then consult relevant records under [docs/adr](./docs/adr).

Focused operating skills live under `plugins/spit-roast/skills/`.

Review architecture projections locally with explicit user approval. Git behavior follows the repository's own instructions.

The distributable plugin lives under `plugins/spit-roast/`. Keep repository governance, ADRs, and release notes at the root; do not copy the earlier market-analysis.md or repository-lessons-analysis.md reports into the package. The distributable package must remain skills-first: no MCP server, app reference, or lifecycle hook is part of v1.

Keep `implementation-plan.md`, `docs/adr/index.json`, and `architecture-contract.yaml` aligned with the ADR files whenever decisions change.

## Verification

- Parse `plugins/spit-roast/plugin.json`, `plugins/spit-roast/.codex-plugin/plugin.json`, `plugins/spit-roast/package.json`, `architecture-contract.yaml`, and `docs/adr/index.json` as valid JSON/YAML.
- Run `hermes plugins validate plugins/spit-roast` and `agy plugin validate plugins/spit-roast` when those CLIs are available.
- Check skill frontmatter under `plugins/spit-roast/skills/` and markdown links in docs before tagging.
