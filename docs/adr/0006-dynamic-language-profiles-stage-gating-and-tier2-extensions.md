---
status: accepted
---

# Use dynamic language profiles, gated workflow stages, and Tier 2 extension packs

Spit-roast v0.1–v0.3.1 hardcoded Rust and Go rules across multiple skills and exposed nine separate skills at the top level, including internal checkpoints (`discover-codebase`, `confirm-language`) that are workflow stages rather than standalone user entrypoints. That structure made adding new languages repetitive, inflated idle prompt context, and left repositories in other languages at a dead end.

We decided:

1. **Gate internal workflow stages under `plugins/spit-roast/references/stages/`.** Expose only genuine user-facing entrypoints under `plugins/spit-roast/skills/`: `spit-roast` (end-to-end workflow, replacing `get-started`), `add-docstrings`, `build-docs`, and `record-demos`. Move `discover`, `confirm-language`, `extend-language`, `blueprint`, `publish-pages`, and `verify-site` into progressive-disclosure stage runbooks read on demand.
2. **Discover language profiles dynamically from YAML-frontmatter Markdown files.** Store built-in Tier 1 profiles under `plugins/spit-roast/references/languages/*.md` (`rust`, `go`, `typescript-javascript`, `python`, `bash`) using a standard frontmatter and six-section schema defined in `plugins/spit-roast/references/language-profile-schema.md`. Skills and stages enumerate installed profiles dynamically instead of hardcoding language lists.
3. **Support Tier 2 language extensions through a four-layer Profile Resolution Chain** (highest precedence first):
   - `<target-repo>/.spit-roast/languages/*.md` (project-specific overrides or custom languages);
   - `~/.config/spit-roast/languages/*.md` (user-local extensions);
   - installed pack repositories matching `spit-roast-lang-*/languages/*.md` (following the `spit-roast-pack.json` contract, supporting single-language or multi-language packs);
   - `<plugin-root>/references/languages/*.md` (bundled Tier 1 profiles).
4. **Provide an opt-in `extend-language` stage** so an agent encountering an unprofiled Tier 2 language (such as Zig, Elixir, Swift, Java/Kotlin, C#, C/C++, or Ruby) can draft a schema-valid profile from `references/language-profile.template.md` and, with user approval, install it locally or scaffold a shareable `spit-roast-lang-<lang>` pack repo.

This extends ADR 0003 while preserving ADR 0001 (package/governance separation), ADR 0002 (skills-first, zero runtime/MCP inside `plugins/spit-roast/`), and ADR 0005 (docstring-first minimal context).
