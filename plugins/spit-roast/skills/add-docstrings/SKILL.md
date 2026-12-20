---
name: add-docstrings
description: Add or improve idiomatic Rust and Go documentation in a confirmed scope while preserving handwritten prose and producing a reviewable diff.
---

# Add docstrings

Use this skill only after the user confirms a language profile and write scope. The goal is useful documentation, not comment noise.

## Before writing

If `docs/blueprints/README.md` exists, read it first to choose the first public surfaces. If it is missing, continue with language discovery and available repository context. Do not require spec-bbq files, ADRs, CONTEXT.md, or any Git BBQ file.

Record the starting state and inspect existing comments, public symbols, tests, examples, README terminology, and error paths. Prefer public API coverage first. Do not overwrite meaningful prose merely to make wording uniform. Do not generate claims about performance, safety, panics, error values, thread safety, or compatibility unless the repository supports them.

Keep generated, vendored, third-party, build, coverage, fixture, and tool-owned paths excluded. Avoid formatting-only churn. Keep changes small enough for a human to review and make the proposed file scope visible before applying it.

## Language idioms

- Rust: use `///` for items and `//!` for modules or crates; document inputs, outputs, errors, panics, safety, feature gates, and examples only when evidenced. Keep links and code examples valid.
- Go: use package comments and comments immediately above exported declarations; begin comments with the exported name when required by local style. Document nil, error, blocking, and side-effect behavior only when evidenced.

Use the repository's formatter and validation commands when available. Typical checks may include Rust formatting, check, tests, and documentation builds, or Go formatting, tests, vetting, and package documentation checks. These are examples, not permission to invent a new toolchain or alter dependency files.

## Review and validation

After writing:

1. Show changed paths and a concise diff summary.
2. Check syntax and formatting without hiding unrelated changes.
3. Verify examples, links, and public-symbol coverage where the repository provides a reliable check.
4. Re-run the relevant tests or documentation checks that are available.
5. Report checks that were skipped, failed, or unavailable; never label unrun checks as passed.

If the source is too ambiguous to document honestly, leave it unchanged and report the question. A partial, trustworthy pass beats a confidently wrong one.

