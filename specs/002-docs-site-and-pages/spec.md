# Specification 002: Documentation Site, Reference Generator, Blueprint & GitHub Pages (`v0.5.0`)

## Overview

Deliver a self-hosted Astro/Starlight documentation site under `site/` with automated GitHub Pages deployment, a zero-dependency Python reference generator at `scripts/gen_docs_reference.py`, TSDoc coverage on the Pi extension shim, a core-component blueprint at `docs/blueprints/README.md`, 3-pass STE80-humanized root documentation, and release `v0.5.0` while preserving ADR 0001 and ADR 0002 boundaries.

Related Architecture Decisions:
- [ADR 0001](../../docs/adr/0001-keep-the-distributable-package-separate-from-repository-governance.md) — Keep the distributable package separate from repository governance.
- [ADR 0002](../../docs/adr/0002-use-a-skills-first-plugin-boundary-for-v1.md) — Keep `plugins/spit-roast/` skills-first with zero runtime or MCP server inside the package.
- [ADR 0004](../../docs/adr/0004-treat-publication-and-homepage-metadata-as-separate-approvals.md) — Treat publication and homepage metadata as separate approvals.
- [ADR 0006](../../docs/adr/0006-dynamic-language-profiles-stage-gating-and-tier2-extensions.md) — Dynamic language profiles, gated workflow stages, and Tier 2 extension packs.

## Functional Requirements

- **FR-1 (Governance, Blueprint & Hygiene):** `.gitignore` MUST ignore `site/node_modules/`, `site/dist/`, and `site/.astro/`. A read-only core component blueprint MUST exist at `docs/blueprints/README.md` matching `plugins/spit-roast/references/stages/blueprint.md`. All non-script tracked files MUST have mode `0644`, and `plugins/spit-roast/` MUST contain no Python files, site assets, MCP configs, or hooks.
- **FR-2 (TSDoc & Zero-Dep Reference Generator):** `plugins/spit-roast/extensions/spit-roast-pi.ts` MUST have clean TSDoc (`/** ... */`) documentation. `scripts/gen_docs_reference.py` (stdlib Python only, outside `plugins/spit-roast/`) MUST dynamically inspect `plugins/spit-roast/skills/*/SKILL.md`, `plugins/spit-roast/references/stages/*.md`, and `plugins/spit-roast/references/languages/*.md` plus `language-profile-schema.md` to generate Markdown reference pages under `site/src/content/docs/reference/{skills,stages,languages,tier2-packs}.md`.
- **FR-3 (Humanized README & Ancillary Docs):** `README.md` MUST open with an engaging "Why Spit-Roast?" value proposition, link to `https://averyfreeman.github.io/spit-roast/` and ecosystem companions (`spec-bbq`, `task-runner`, `plugin-governor`), remain aligned with `plugins/spit-roast/README.md` and `docs/*.md`, and pass 3 passes of STE80 humanization checked via `ste_check.py`.
- **FR-4 (Astro Starlight Site):** `site/` MUST be a pnpm-managed Astro 7 (`^7.5.5`) + Starlight (`^0.43.4`) site with `site: 'https://averyfreeman.github.io'`, `base: process.env.DOCS_BASE ?? '/spit-roast'`, `passthroughImageService()`, a splash landing page using `site/src/assets/hero.png`, hand-authored guides (`getting-started`, `dynamic-profiles`, `tier2-extension-packs`, `workflow-stages`), architecture pages (`blueprint`, `adrs`), and the generated reference pages. `site/pnpm-lock.yaml` MUST be committed and `pnpm --dir site build` MUST succeed cleanly.
- **FR-5 (GitHub Pages Workflow & `v0.5.0` Release):** `.github/workflows/pages.yml` MUST use least-privilege permissions, run unit tests, regenerate reference docs, build `site/` with frozen lockfile, and deploy via `actions/upload-pages-artifact@v3` and `actions/deploy-pages@v4`. Version `0.5.0` MUST be consistent across all manifests, Pi shim, READMEs, `docs/evaluation-matrix.md`, and `tests/test_spit_roast_spec.py`.
- **FR-6 (Pages Enablement, Metadata & Issue Closure):** GitHub Pages workflow deployment MUST be enabled on `averyfreeman/spit-roast`, repository description/homepage/topics MUST be updated, and all spec issues (`#9`–`#14`) MUST be closed citing the release commit SHA, `v0.5.0`, and live site URL.

## Acceptance Criteria

- `python3 scripts/gen_docs_reference.py` exits `0` and produces all four reference pages cleanly.
- `python3 -m unittest discover -s tests -v` passes all tests including `0.5.0` version parity, `site/astro.config.mjs`, and `.github/workflows/pages.yml` assertions.
- `hermes plugins validate plugins/spit-roast` exits `0` with zero warnings.
- `agy plugin validate plugins/spit-roast` exits `0` reporting `skills 4`.
- `pnpm --dir site build` exits `0` and writes static output to `site/dist/`.
- Annotated tag `v0.5.0` is pushed on `main`, Pages deployment completes, and issues `#9`–`#14` are closed.
