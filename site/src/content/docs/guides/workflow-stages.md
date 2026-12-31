---
title: Workflow Stages
description: How Spit-Roast separates 4 user-facing skills from 6 gated internal stage runbooks to protect prompt context and enforce explicit approvals.
---

Spit-Roast keeps your harness menu focused by exposing only **4 user-facing skills** (`spit-roast`, `add-docstrings`, `build-docs`, `record-demos`). Internal checkpoints live under `plugins/spit-roast/references/stages/` and load only when a workflow reaches them.

## End-to-end stage sequence

1. **Scope clarification** — Confirm whether you want read-only discovery, a docstring pass, a Starlight site, terminal demos, Pages publication, or the full workflow.
2. **`discover` (read-only)** — Enumerate profiles across the four-layer Profile Resolution Chain and scan manifests, extensions, and first-line shebangs without running project scripts.
3. **`extend-language` (opt-in)** — When an unprofiled Tier 2 language is found, draft a schema-valid profile and install it locally or scaffold a `spit-roast-lang-<name>` pack only with explicit approval.
4. **`confirm-language` (mandatory gate)** — Require explicit approval of profile `id`(s), docstring dialect(s), write roots, and exclusions before editing any source file.
5. **`blueprint` (optional, read-only over source)** — Write `docs/blueprints/README.md` mapping core components, test seams, and top-five documentation priorities.
6. **`add-docstrings`** — Apply bounded, reviewable docstrings following the confirmed profile while preserving valuable handwritten comments and directives.
7. **`build-docs`** — Build or improve an Astro Starlight site that integrates each profile's native `doc_generators` alongside hand-authored guides.
8. **`record-demos` (optional)** — Capture deterministic fixture-backed asciinema `.cast` recordings with PNG posters when a terminal walkthrough teaches better than prose.
9. **`publish-pages` (separate approval)** — Create or verify a least-privilege GitHub Actions workflow, build locally first, and publish the Pages artifact.
10. **`verify-site` (optional, advisory)** — Run host browser checks at desktop and narrow viewports; browser unavailability is reported honestly and never blocks core work.

## Single-stage execution

You do not have to run the entire pipeline. Invoking `spit-roast` for a single checkpoint (such as read-only discovery or a `docs/blueprints/README.md` pass handed off from [spec-bbq](https://github.com/averyfreeman/spec-bbq)) completes that stage and stops cleanly without expanding into writes or remote actions.

See the generated [Gated Workflow Stages reference](../../reference/stages/) for the live index extracted directly from `plugins/spit-roast/references/stages/*.md`.
