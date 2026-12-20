---
name: get-started
description: Route repository documentation work through discovery, confirmation, optional blueprint, source docstrings, docs build, demos, publication, and verification.
---

# Get started

Use this skill when a user asks to make a repository easier to understand, add docstrings, create a documentation site, prepare GitHub Pages, or “spit-roast” a codebase.

## Operating shape

Treat the workflow as a sequence of reviewable passes:

1. Clarify whether the user wants analysis only, a local diff, a branch or pull request, a Pages publication, or the whole sequence.
2. Read applicable repository instructions and run the read-only discovery skill.
3. Present language candidates, roots, evidence, confidence, and exclusions. Ask the user to confirm or override the profile before source writes.
4. Offer the optional `blueprint` skill to write `docs/blueprints/README.md`. If the user declines or the repository has no clear blueprint need, continue.
5. Add docstrings in a bounded, reviewable change. Keep generated and vendored trees out unless the user explicitly opts in.
6. Ask before creating or materially changing a documentation site. Use `build-docs` to keep the landing page, navigation, generated references, and maintenance notes coherent.
7. Record demos only when they teach something. Prefer deterministic `.cast` recordings with PNG posters or stills.
8. Build and validate the site before proposing GitHub Pages deployment with `publish-pages`.
9. Run optional browser verification with `verify-site` after a build or deployment. A browser limitation is a reportable result, not a reason to discard useful local work.

Do not silently expand an analysis request into a write, install, publish, remote, or metadata mutation. When the user asks for a single stage, stop after that stage and report what remains.

## Default safety boundaries

- Never write source files before explicit language-profile confirmation.
- Never push, create a public remote, change a branch, or publish a site without the host and repository approval gates being satisfied.
- Preserve meaningful handwritten documentation and show a diff summary.
- Do not invent behavior to make a docstring sound complete; mark uncertainty and ask.
- Keep credentials, tokens, private source, and unredacted terminal output out of docs and media.
- A missing optional context file never blocks the workflow. The target repo root and user approval for writes are the only required inputs.

## Handoff

End each pass with the files changed, validation actually run, skipped checks and why, unresolved choices, and the next safe action. A small, honest plate is better than a giant mystery casserole.

