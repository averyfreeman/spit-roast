# Stage: Confirm the Language Profile

Run this stage after [discover.md](./discover.md) and **before any source write**. Automatic detection is a helpful guess; it is never authorization to edit source files.

## 1. Load matched profiles dynamically

For each matched candidate from discovery, load its resolved profile Markdown file from the Profile Resolution Chain defined in [language-profile-schema.md](../language-profile-schema.md). Read its `## Public surface`, `## Default exclusions`, `## Confirmation questions`, and `## Docstring idioms` sections.

If the user wants to document a language with no installed profile, pause confirmation and run [extend-language.md](./extend-language.md) first so a schema-valid profile is approved and installed before any docstring edits.

## 2. Ask for a bounded decision

Present the discovered profile(s), source layer (repo override, user local, Tier 2 pack, or bundled Tier 1), source roots, evidence, confidence, and exclusions. Ask the user to confirm or override:

- language profile(s) and exact write roots to include;
- public API / symbol scope and whether tests, examples, or internal helpers are in scope;
- every profile-specific choice listed under that profile's `## Confirmation questions` (such as docstring dialect when a language has multiple conventions);
- generated, vendored, fixture, and third-party exclusions;
- whether changes stay in the current working tree, use a branch, or target a pull request.

For polyglot repositories, confirm each language profile and its write roots separately.

If the user does not confirm, remain in read-only analysis mode. If the user overrides detection, record the override and its exact scope rather than treating it as a discovery fact.

## 3. Confirmation record

Before handing off to `add-docstrings` (or optional [blueprint.md](./blueprint.md)), summarize:

- approved profile `id`(s), file path(s), and confirmed docstring dialect(s);
- approved write roots and explicit exclusions;
- available validation commands to run after edits;
- any unresolved questions.

If any boundary remains ambiguous, ask before widening the write scope.
