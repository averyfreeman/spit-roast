---
title: Workflow Stages
description: How Spit-Roast separates 5 user-facing skills from 6 gated internal stage runbooks and host-gated manpage resources to protect prompt context and enforce explicit approvals.
---

Spit-Roast keeps your harness menu focused by exposing only **5 user-facing skills** (`spit-roast`, `add-docstrings`, `build-docs`, `build-man`, `record-demos`). Internal checkpoints live under `plugins/spit-roast/references/stages/` and host-specific manpage guides (`mandoc`, `man-db`, contingency install) stay gated under `plugins/spit-roast/skills/build-man/resources/`, loading strictly on demand.

## End-to-end stage sequence

1. **Scope clarification** — Confirm whether you want read-only discovery, a docstring pass, Unix man pages, a Starlight site, terminal demos, Pages publication, or the full workflow.
2. **`discover` (read-only)** — Enumerate profiles across the four-layer Profile Resolution Chain and scan manifests, extensions, and first-line shebangs without running project scripts.
3. **`extend-language` (opt-in)** — When an unprofiled Tier 2 language is found, draft a schema-valid profile and install it locally or scaffold a `spit-roast-lang-<name>` pack only with explicit approval.
4. **`confirm-language` (mandatory gate)** — Require explicit approval of profile `id`(s), docstring dialect(s), write roots, and exclusions before editing any source file.
5. **`blueprint` (optional, read-only over source)** — Write `docs/blueprints/README.md` mapping core components, test seams, and top-five documentation priorities.
6. **`add-docstrings`** — Apply bounded, reviewable docstrings following the confirmed profile while preserving valuable handwritten comments and directives.
7. **`build-docs`** — Build or improve an Astro Starlight site that integrates each profile's native `doc_generators` alongside hand-authored guides.
8. **`build-man` (CLI / terminal repos)** — Run read-only host discovery (`mandoc` vs. `man-db`), load only the matching gated resource under `skills/build-man/resources/`, author portable `mdoc(7)` (or preserve existing manpage formats), and lint cleanly.
9. **`record-demos` (optional)** — Capture deterministic fixture-backed asciinema `.cast` recordings with PNG posters. For terminal/CLI applications, load `skills/record-demos/resources/terminal-app-command-demos.md` to merge demos into the unified Command Reference page (compact resizable demo on the left, written command + sub-arguments on the right) instead of a separate Demos section.
10. **`publish-pages` (separate approval)** — Create or verify a least-privilege GitHub Actions workflow, build locally first, and publish the Pages artifact.
11. **`verify-site` (optional, advisory)** — Run host browser checks at desktop and narrow viewports; browser unavailability is reported honestly and never blocks core work.

## Single-stage execution

You do not have to run the entire pipeline. Invoking `spit-roast` for a single checkpoint (such as read-only discovery or a `docs/blueprints/README.md` pass handed off from [spec-bbq](https://github.com/averyfreeman/spec-bbq)) completes that stage and stops cleanly without expanding into writes or remote actions.

See the generated [Gated Workflow Stages reference](../../reference/stages/) for the live index extracted directly from `plugins/spit-roast/references/stages/*.md`.
