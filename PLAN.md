# Spit-Roast Implementation Plan

> **For agentic workers:** Use `task-runner:run-tasks` against the active task plan in [`specs/002-docs-site-and-pages/tasks.md`](specs/002-docs-site-and-pages/tasks.md).

## Active Specification (`v0.5.0`)

- **Spec:** [`specs/002-docs-site-and-pages/spec.md`](specs/002-docs-site-and-pages/spec.md)
- **Tasks:** [`specs/002-docs-site-and-pages/tasks.md`](specs/002-docs-site-and-pages/tasks.md) (GitHub Issues `#9`–`#14`)
- **Blueprint:** [`docs/blueprints/README.md`](docs/blueprints/README.md)
- **Goal:** Ship a dynamically generated Astro/Starlight documentation site under `site/`, least-privilege GitHub Pages deployment, TSDoc coverage on the Pi extension shim, zero-dep reference generation (`scripts/gen_docs_reference.py`), STE80-humanized root documentation, and release `v0.5.0`.

## Completed Specifications

- **`v0.4.0` Polyglot Dynamic Profiles & Stage Gating:** [`specs/001-polyglot-dynamic-profiles-v040/spec.md`](specs/001-polyglot-dynamic-profiles-v040/spec.md) and [`specs/001-polyglot-dynamic-profiles-v040/tasks.md`](specs/001-polyglot-dynamic-profiles-v040/tasks.md) (GitHub Issues `#1`–`#8`, released as `v0.4.0`).

## Global Constraints

- Respect [ADR 0001](docs/adr/0001-keep-the-distributable-package-separate-from-repository-governance.md): keep repository governance, ADRs, `PLAN.md`, `specs/`, `scripts/`, `site/`, and `tests/` outside `plugins/spit-roast/`.
- Respect [ADR 0002](docs/adr/0002-use-a-skills-first-plugin-boundary-for-v1.md): keep `plugins/spit-roast/` skills-first with zero MCP server, app reference, lifecycle hook, or Python runtime inside the distributable package.
- Respect [ADR 0003](docs/adr/0003-detect-language-profiles-then-require-confirmation-before-source-writes.md) and [ADR 0005](docs/adr/0005-docstring-first-boundary-and-minimal-context.md): read-only discovery, explicit language-profile confirmation before source writes, minimal context requirements.
- Respect [ADR 0006](docs/adr/0006-dynamic-language-profiles-stage-gating-and-tier2-extensions.md): enumerate language profiles dynamically via the four-layer Profile Resolution Chain rather than hardcoding a language subset.
- Keep all non-script tracked files at mode `0644` (no stray executable bits).
- Use stdlib-only Python (`unittest`) in `tests/test_spit_roast_spec.py` and `scripts/gen_docs_reference.py`.

## Verification Gate

```bash
python3 -m unittest discover -s tests -v \
  && hermes plugins validate plugins/spit-roast \
  && agy plugin validate plugins/spit-roast \
  && pnpm --dir site build
```
