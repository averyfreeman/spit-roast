---
name: spit-roast
description: "End-to-end polyglot repository documentation workflow: discover languages dynamically, confirm or extend profiles, add source docstrings, build an Astro/Starlight docs site, author Unix man pages, record demos, and prepare GitHub Pages."
---

# Spit-Roast

Use this skill when a user asks to make a repository easier to understand, add docstrings, build a documentation site, prepare GitHub Pages, or "spit-roast" a codebase.

## Operating shape

Treat the workflow as a sequence of reviewable stages. Read each stage runbook on demand instead of loading every reference up front:

1. Clarify whether the user wants analysis only, a docstring diff, Unix man pages, a docs site, terminal demos, a Pages publication, or the full end-to-end pass.
2. Run read-only discovery via [discover.md](../../references/stages/discover.md) using the dynamic Profile Resolution Chain in [language-profile-schema.md](../../references/language-profile-schema.md).
3. If an unprofiled language is detected and the user wants first-class support, run [extend-language.md](../../references/stages/extend-language.md) to draft and install a schema-valid Tier 2 profile locally or as a `spit-roast-lang-*` pack.
4. Require explicit profile, dialect, root, and exclusion confirmation via [confirm-language.md](../../references/stages/confirm-language.md) before any source write.
5. Offer the optional [blueprint.md](../../references/stages/blueprint.md) stage to write `docs/blueprints/README.md`. Skip cleanly if declined or unnecessary.
6. Apply bounded, reviewable docstring edits using [add-docstrings](../add-docstrings/SKILL.md).
7. Ask before creating or materially changing a documentation site; use [build-docs](../build-docs/SKILL.md) to integrate generated references and hand-authored guides.
8. For CLI tools, daemons, or terminal utilities, offer [build-man](../build-man/SKILL.md) to author and validate Unix man pages using read-only host discovery (`mandoc` vs. `man-db`).
9. Record deterministic terminal walkthroughs with [record-demos](../record-demos/SKILL.md) only when a demo teaches something better than prose.
10. Build and validate locally before proposing GitHub Pages deployment via [publish-pages.md](../../references/stages/publish-pages.md).
11. Optionally run browser checks via [verify-site.md](../../references/stages/verify-site.md). Browser unavailability is reportable, never a blocker for docstrings, man pages, or site builds.

Do not silently expand an analysis request into a write, install, publish, remote, or metadata mutation. When the user asks for a single stage, stop after that stage and report what remains.

## Default safety boundaries

- Never write source files before explicit language-profile confirmation.
- Never install a language profile or scaffold a pack repo without explicit approval.
- Never push, switch branches, create a public remote, or publish a site without satisfying host and repository approval gates.
- Preserve meaningful handwritten documentation and show a concise diff summary.
- Never invent behavior to make a docstring sound complete; mark uncertainty and ask.
- Keep credentials, tokens, private source, and unredacted terminal output out of docs and media.
- A missing optional context file (`AGENTS.md`, `CONTEXT.md`, ADRs, specs, or `docs/blueprints/README.md`) never blocks the workflow.

## Handoff

End each pass with the files changed, validation commands actually run, skipped checks and why, unresolved choices, and the next safe action.
