# Spit-Roasted Project Documentation (`spit-roast`)

Spit-Roasted Project Documentation (`v0.7.1`) helps coding agents (**Hermes Agent**, **Pi Coder**, **Codex**, and **Antigravity CLI / IDE**) turn polyglot repositories into readable source docstrings, portable Unix man pages, navigable documentation sites, and deterministic terminal demos. It starts with a read-only discovery pass, confirms the active language profile(s) before writing, and loads internal workflow stages and host-specific resources on demand.

Full guides and generated references live at **[averyfreeman.github.io/spit-roast](https://averyfreeman.github.io/spit-roast/)**.

## User-facing skills

- **`spit-roast`** — End-to-end documentation workflow (discovery -> confirmation/extension -> optional blueprint -> docstrings -> docs site -> demos -> Pages -> browser verification).
- **`add-docstrings`** — Standalone source docstring pass with dynamic language discovery and confirmation.
- **`build-docs`** — Astro/Starlight-style documentation site builder integrating each language profile's native `doc_generators`, plus optional GitHub Pages and browser verification stages.
- **`build-man`** — Portable Unix man-page author and linter (`mdoc(7)` default) with read-only host discovery gating `resources/mandoc.md`, `resources/man-db.md`, and `resources/install-toolchain.md`.
- **`record-demos`** — Deterministic asciinema `.cast` terminal recordings with PNG posters and a gated left-demo / right-description Command Reference layout for terminal apps (`skills/record-demos/resources/terminal-app-command-demos.md`).

## Dynamic language profiles & Tier 2 extensions

Language profiles are self-describing YAML-frontmatter Markdown files discovered dynamically through the four-layer Profile Resolution Chain (`references/language-profile-schema.md`):

1. `<target-repo>/.spit-roast/languages/*.md` (repo-local overrides)
2. `~/.config/spit-roast/languages/*.md` (user-local extensions)
3. Installed `spit-roast-lang-*/languages/*.md` Tier 2 language packs
4. Bundled Tier 1 profiles in `references/languages/`: **Rust**, **Go**, **TypeScript / JavaScript** (TSDoc / JSDoc), **Python** (PEP 257 / Google / NumPy / Sphinx-reST), and **Bash / POSIX Shell** (`shdoc` / structured comments).

When a repository uses an unprofiled Tier 2 language (such as Zig, Elixir, Swift, Java/Kotlin, C#, C/C++, or Ruby), `spit-roast` offers an opt-in `extend-language` stage to draft a schema-valid profile locally or scaffold a shareable `spit-roast-lang-<name>` pack.

## What is intentionally not included

Version 0.7.1 remains skills-first: no MCP server, app reference, lifecycle hook, or Python runtime is bundled in `plugins/spit-roast/`. See `references/dependencies.md` (and the repository-root `./scripts/install-deps.sh` helper) for optional companion workstation tools.

## A safe default

Start with discovery when a repository is unfamiliar: *"Discover this repository's language profiles and propose a docstring and documentation-site plan without changing files."*
