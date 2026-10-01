---
name: confirm-language
description: Turn repository language evidence into an explicit user-approved profile and write scope before any docstring mutation.
---

# Confirm the language profile

Use this skill after discovery and before any source write. Automatic detection is a helpful guess; it is never authorization.

## Ask for a bounded decision

Show the user the proposed languages, source roots, evidence, confidence, and exclusions. Ask them to confirm or override:

- language or languages and the roots to include;
- public API or symbol scope;
- whether tests, examples, or internal APIs are in scope;
- doc-comment style and terminology to preserve;
- generated, vendored, fixture, and third-party exclusions;
- whether changes should stay local, use a branch, or be prepared for a pull request.

If the user does not confirm, remain in analysis mode. If the user overrides detection, record the override and its scope instead of silently treating it as a discovery fact. For mixed repositories, confirm each profile separately.

## Rust profile

Prefer `///` item documentation and `//!` module or crate documentation. Preserve existing intra-doc links and examples. Describe ownership, error behavior, panics, safety requirements, and feature gates only when the source or tests support the claim. Use the repository's own formatting and validation commands when available.

## Go profile

Place documentation immediately above exported packages, types, functions, methods, and variables. Start exported symbol comments with the symbol name when that is the repository convention. Explain errors, nil behavior, concurrency expectations, and side effects only when supported by implementation or tests. Respect the repository's formatting and test conventions.

## Confirmation record

Before handing off to docstring seasoning, summarize the approved profile, write roots, exclusions, validation commands, and unresolved questions. If any of those are ambiguous, ask instead of widening the mutation.

