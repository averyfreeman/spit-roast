---
title: Architecture Decisions (ADRs)
description: Summary of Architecture Decision Records 0001 through 0007 governing Spit-Roast's package boundary, skills-first design, dynamic profiles, gated manpage resources, and approval gates.
---

Durable architectural decisions live under [`docs/adr/`](https://github.com/averyfreeman/spit-roast/tree/main/docs/adr) and are indexed in [`docs/adr/index.json`](https://github.com/averyfreeman/spit-roast/blob/main/docs/adr/index.json) alongside [`architecture-contract.yaml`](https://github.com/averyfreeman/spit-roast/blob/main/architecture-contract.yaml).

## Decision index

| ADR | Status | Decision |
| :--- | :--- | :--- |
| [ADR 0001](https://github.com/averyfreeman/spit-roast/blob/main/docs/adr/0001-keep-the-distributable-package-separate-from-repository-governance.md) | Accepted | Keep the distributable package strictly under `plugins/spit-roast/`, separate from repository governance, ADRs, specs, scripts, tests, and docs site scaffolding. |
| [ADR 0002](https://github.com/averyfreeman/spit-roast/blob/main/docs/adr/0002-use-a-skills-first-plugin-boundary-for-v1.md) | Accepted | Use a skills-first plugin boundary with zero MCP servers, app references, lifecycle hooks, or Python runtimes inside `plugins/spit-roast/`. |
| [ADR 0003](https://github.com/averyfreeman/spit-roast/blob/main/docs/adr/0003-detect-language-profiles-then-require-confirmation-before-source-writes.md) | Accepted | Run a read-only discovery pass over manifests, extensions, and structure, then require explicit user confirmation before any source write. |
| [ADR 0004](https://github.com/averyfreeman/spit-roast/blob/main/docs/adr/0004-treat-publication-and-homepage-metadata-as-separate-approvals.md) | Accepted | Treat local site builds, GitHub Actions workflow edits, GitHub Pages publication, and repository homepage metadata as distinct operations with separate approvals. |
| [ADR 0005](https://github.com/averyfreeman/spit-roast/blob/main/docs/adr/0005-docstring-first-boundary-and-minimal-context.md) | Accepted | Keep a docstring-first boundary with minimal required context: only a repository root, read access, write approval, and confirmed language profile are required. |
| [ADR 0006](https://github.com/averyfreeman/spit-roast/blob/main/docs/adr/0006-dynamic-language-profiles-stage-gating-and-tier2-extensions.md) | Accepted | Gate internal workflow stages under `references/stages/`, resolve language profiles dynamically via the four-layer Profile Resolution Chain, and support opt-in Tier 2 packs. |
| [ADR 0007](https://github.com/averyfreeman/spit-roast/blob/main/docs/adr/0007-add-build-man-skill-with-ecosystem-gated-resources.md) | Accepted | Expose `build-man` as the fifth user-facing skill and gate host-specific `mandoc`, `man-db`, and contingency toolchain install guides under `skills/build-man/resources/`. |

## Enforced invariants

`tests/test_spit_roast_spec.py` verifies on every test run that:

- `docs/adr/index.json` and `architecture-contract.yaml` list the exact same ADR filenames as `docs/adr/*.md`.
- `plugins/spit-roast/` contains no forbidden MCP/hook files, Python scripts, or research reports.
- Every non-script file in the repository stays at mode `0644`.
- All user-facing skills route dynamically through `references/stages/` and `language-profile-schema.md`.
