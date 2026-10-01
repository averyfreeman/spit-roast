---
name: get-started
description: Route repository documentation work through discovery, confirmation, source seasoning, site splaying, and safe publication.
---

# Get started

Use this skill when a user asks to make a repository easier to understand, add docstrings, create a documentation site, prepare GitHub Pages, or “spit-roast” a codebase.

## Operating shape

Treat the workflow as a sequence of reviewable passes:

1. Clarify whether the user wants analysis only, a local diff, a branch or pull request, a Pages publication, a repository homepage update, or the whole sequence.
2. Read applicable repository instructions and run the read-only discovery skill.
3. Present language candidates, roots, evidence, confidence, and exclusions. Ask the user to confirm or override the profile before source writes.
4. Season docstrings in a bounded, reviewable change. Keep generated and vendored trees out unless the user explicitly opts in.
5. Ask before creating or materially changing a documentation site. Use the splaying skill to keep the landing page, navigation, generated references, and maintenance notes coherent.
6. Add terminal demos only when they teach something. Prefer deterministic `.cast` recordings with PNG posters or stills.
7. Build and validate the site before proposing GitHub Pages deployment.
8. Treat the repository homepage metadata operation as separate from Pages deployment and ask for its own confirmation.
9. Run optional browser verification after a build or deployment. A browser limitation is a reportable result, not a reason to discard useful local work.

Do not silently expand an analysis request into a write, install, publish, remote, or metadata mutation. When the user asks for a single stage, stop after that stage and report what remains.

## Default safety boundaries

- Never write source files before explicit language-profile confirmation.
- Never change the repository `homepage` field merely because a Pages URL exists.
- Never push, create a public remote, change a branch, or publish a site without the host and repository approval gates being satisfied.
- Preserve meaningful handwritten documentation and show a diff summary.
- Do not invent behavior to make a docstring sound complete; mark uncertainty and ask.
- Keep credentials, tokens, private source, and unredacted terminal output out of docs and media.

## Handoff

End each pass with the files changed, validation actually run, skipped checks and why, unresolved choices, and the next safe action. A small, honest plate is better than a giant mystery casserole.

