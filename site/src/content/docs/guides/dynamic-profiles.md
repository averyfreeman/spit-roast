---
title: Dynamic Language Profiles
description: How Spit-Roast discovers language support from YAML-frontmatter Markdown files using the four-layer Profile Resolution Chain.
---

Instead of hardcoding a fixed subset of languages inside skill instructions, Spit-Roast discovers language support dynamically from self-describing Markdown profile files.

## Four-layer Profile Resolution Chain

When `discover.md`, `confirm-language.md`, `add-docstrings`, or `build-docs` runs, it scans four layers in precedence order. If two profiles share the same `id`, the higher layer wins:

1. **Repository-local overrides:** `<target-repo>/.spit-roast/languages/*.md`
2. **User-local extensions:** `~/.config/spit-roast/languages/*.md`
3. **Installed Tier 2 language packs:** `~/.agents/plugins/spit-roast-lang-*/languages/*.md` (and sibling `spit-roast-lang-*` directories under active harness plugin roots)
4. **Bundled Tier 1 profiles:** `<spit-roast-plugin-root>/references/languages/*.md`

## Bundled Tier 1 profiles

Five Tier 1 profiles ship out of the box:

- **Rust (`rust`)** — `///` and `//!` Rustdoc comments, doctest safety, and `cargo doc`.
- **Go (`go`)** — Package and exported symbol doc comments matching `go doc` and `pkgsite`.
- **TypeScript / JavaScript (`typescript-javascript`)** — TSDoc for TypeScript (no redundant `{Type}` annotations), JSDoc for JavaScript, `typedoc` / `starlight-typedoc`, and explicit disambiguation so an Astro/Starlight `docs/package.json` is never mistaken for primary TS/JS application source.
- **Python (`python`)** — PEP 257 docstrings preserving existing Google, NumPy, or Sphinx-reST dialect (defaulting to Google) while excluding `.venv/` and `__pycache__/`.
- **Bash / POSIX Shell (`bash`)** — `shdoc` or structured `#` comments, read-only first-line shebang inspection for extensionless scripts, and strict preservation of shebangs and `shellcheck` directives.

## Docs-site disambiguation

Polyglot and non-JS repositories often include a `package.json` inside `docs/`, `site/`, or `website/` to build an Astro, Starlight, VitePress, Docusaurus, or Nextra site. The `typescript-javascript` profile requires `discover.md` to classify those directories as documentation infrastructure rather than proposing a TypeScript docstring pass over site scaffolding.

## Full generated profile table

Inspect every bundled profile's live frontmatter fields, manifests, extensions, shebangs, and `doc_generators` in the generated [Tier 1 Language Profiles reference](../../reference/languages/).
