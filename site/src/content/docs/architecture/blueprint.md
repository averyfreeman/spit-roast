---
title: Core Component Blueprint
description: Architectural map of Spit-Roast's distributable package boundary, root governance tooling, dependency direction, and verification seams.
---

Spit-Roast keeps a strict one-way boundary between the portable distributable plugin under `plugins/spit-roast/` and repository-root governance, tests, reference generation, and this Starlight documentation site.

Source blueprint: [`docs/blueprints/README.md`](https://github.com/averyfreeman/spit-roast/blob/main/docs/blueprints/README.md).

## Dependency direction

```text
Harnesses (Hermes / Pi / Codex / Antigravity)
  └──► plugins/spit-roast/ (manifests, skills/, extensions/)
         └──► plugins/spit-roast/references/stages/*.md
                └──► Profile Resolution Chain (repo -> user -> Tier 2 packs -> references/languages/*.md)

Repository Root Tooling (outside distributable package per ADR 0001)
  ├──► tests/test_spit_roast_spec.py  ──reads──► plugins/spit-roast/, docs/adr/, specs/, site/, .github/
  └──► scripts/gen_docs_reference.py  ──reads──► plugins/spit-roast/{skills,references}/
                                      ──writes─► site/src/content/docs/reference/*.md
                                                   └──► site/ (Astro Starlight) ──► site/dist/ (GitHub Pages)
```

## Core components

| Component | Path | Responsibility |
| :--- | :--- | :--- |
| Distributable manifests | `plugins/spit-roast/{plugin.json,.codex-plugin/plugin.json,package.json}` | Declare metadata, keywords, skills root, and harness bindings. |
| User-facing skills | `plugins/spit-roast/skills/*/SKILL.md` | Expose `spit-roast`, `add-docstrings`, `build-docs`, `build-man` (with gated `resources/*.md`), and `record-demos`. |
| Gated stage runbooks | `plugins/spit-roast/references/stages/*.md` | Progressive-disclosure stages loaded on demand. |
| Dynamic language profiles | `plugins/spit-roast/references/languages/*.md` | Bundled Tier 1 profiles plus schema and template for Tier 2 extensions. |
| Pi extension shim | `plugins/spit-roast/extensions/spit-roast-pi.ts` | Registers `/spit-roast-info` in Pi Coder. |
| Governance & ADRs | `CONTEXT.md`, `AGENTS.md`, `architecture-contract.yaml`, `docs/adr/`, `specs/` | Durable project vocabulary, ADRs `0001`–`0007`, and feature specs. |
| Spec test suite | `tests/test_spit_roast_spec.py` | Zero-dependency Python `unittest` contract and boundary verification. |
| Reference generator, onboarding & site | `scripts/gen_docs_reference.py`, `scripts/install-deps.sh`, `site/`, `.github/workflows/pages.yml` | Extracts live plugin metadata into Starlight pages, onboards optional workstation dependencies by tier, and deploys to GitHub Pages. |

## Verification seams

Run the full local gate before tagging or publishing:

```bash
python3 -m unittest discover -s tests -v \
  && python3 scripts/gen_docs_reference.py \
  && hermes plugins validate plugins/spit-roast \
  && agy plugin validate plugins/spit-roast \
  && pnpm --dir site build
```
