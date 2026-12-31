---
name: add-docstrings
description: Discover languages dynamically, confirm a language profile and write scope, and add idiomatic source docstrings while preserving handwritten prose and producing a reviewable diff.
---

# Add docstrings

Use this skill when the user wants to add or improve source-level docstrings without necessarily building a documentation site. The goal is accurate, idiomatic documentation at the definition site, not comment noise.

## Before writing

1. If no confirmed language profile exists yet in this session, run [discover.md](../../references/stages/discover.md) first (read-only), then [confirm-language.md](../../references/stages/confirm-language.md) to get explicit user approval before editing source files.
2. If the repository uses an unprofiled language, offer [extend-language.md](../../references/stages/extend-language.md) so a schema-valid profile is approved before writing.
3. If `docs/blueprints/README.md` exists, read it to prioritize public surfaces (or offer optional [blueprint.md](../../references/stages/blueprint.md)). Never require `AGENTS.md`, `CONTEXT.md`, ADRs, or specs.
4. Load the confirmed language profile file(s) from the Profile Resolution Chain defined in [language-profile-schema.md](../../references/language-profile-schema.md).
5. Record the starting state and inspect existing comments, public symbols, tests, examples, README terminology, and error paths. Prefer public API coverage first.

## Editing rules

- Follow the confirmed profile's `## Public surface`, `## Default exclusions`, and `## Docstring idioms` sections (and the user's confirmed dialect when a language supports multiple formats).
- Preserve meaningful handwritten prose; do not rewrite accurate comments solely for uniform phrasing.
- Preserve language directives, shebangs, linter pragmas, type-ignore annotations, build tags, and working doctests/examples.
- Never claim performance, safety, panics, exceptions, error values, thread safety, exit codes, or compatibility guarantees unless the code or tests support them.
- Keep generated, vendored, third-party, build, coverage, fixture, and tool-owned paths excluded unless explicitly opted in.
- Keep changes bounded and reviewable; avoid formatting-only churn outside touched symbols.

## Validation and review

After writing:

1. Show changed paths and a concise diff summary.
2. Run only the checks listed under the confirmed profile's `## Validation and docs bridge` that are actually installed and configured in the repository. Never invent a new toolchain or silently alter dependency files.
3. Verify syntax, formatting, links, examples, and public-symbol coverage where reliable checks exist.
4. Report every check actually run, plus any checks skipped, failed, or unavailable; never label unrun checks as passed.

If a symbol's behavior is too ambiguous to document honestly, leave it unchanged and report the open question.
