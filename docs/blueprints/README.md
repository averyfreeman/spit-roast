# Core Component Blueprint (`spit-roast`)

`spit-roast` is a skills-first, polyglot documentation plugin for Hermes Agent, Pi Coder, OpenAI Codex CLI, and Antigravity CLI/IDE. It separates a portable distributable package under `plugins/spit-roast/` from repository governance, specification tests, reference-generation tooling, and the self-hosted Astro/Starlight documentation site at the repository root.

## Core Components

| Name | Path | Responsibility | Public Interface | Data Owned | Entry Points |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Distributable Plugin Manifests | `plugins/spit-roast/plugin.json`, `plugins/spit-roast/.codex-plugin/plugin.json`, `plugins/spit-roast/package.json` | Declare plugin metadata, keywords, skills directory, and harness-specific interface bindings across Hermes, Codex, Pi, and Antigravity. | JSON manifests conforming to Agent Plugins v1, Codex plugin manifest, and Pi package schema. | Version, description, capabilities, icons, and skill/extension exports. | Harness plugin loaders (`hermes`, `pi`, `codex`, `agy`). |
| User-Facing Skills | `plugins/spit-roast/skills/` (`spit-roast`, `add-docstrings`, `build-docs`, `build-man`, `record-demos`) | Expose the five streamlined entrypoints for end-to-end documentation, standalone docstrings, Starlight site building, Unix man pages, and terminal demos. | YAML-frontmatter `SKILL.md` contracts discovered by coding harnesses, plus skill-local gated `resources/*.md` (e.g., `build-man/resources/{mandoc,man-db,install-toolchain}.md`). | Stage routing rules, host-gated manpage runbooks, safety boundaries, and user handoff checklists. | Slash commands / skill invocation in supported harnesses. |
| Gated Stage Runbooks | `plugins/spit-roast/references/stages/` | Hold progressive-disclosure internal stages (`discover`, `confirm-language`, `extend-language`, `blueprint`, `publish-pages`, `verify-site`). | Relative Markdown runbooks loaded on demand by user-facing skills. | Read-only discovery steps, confirmation gates, Tier 2 bootstrapping, and Pages checks. | Loaded by `spit-roast`, `add-docstrings`, and `build-docs` skills. |
| Dynamic Language Profiles & Schema | `plugins/spit-roast/references/language-profile-schema.md`, `language-profile.template.md`, `languages/*.md` | Define the four-layer Profile Resolution Chain, Tier 2 `spit-roast-pack.json` contract, and five bundled Tier 1 profiles (Rust, Go, TS/JS, Python, Bash). | Standardized YAML frontmatter + 6 required Markdown sections per language profile. | Manifest signals, file extensions, shebangs, exclusions, docstring idioms, and `doc_generators`. | Enumerated dynamically by `discover.md`, `confirm-language.md`, `add-docstrings`, and `build-docs`. |
| Pi Extension Shim | `plugins/spit-roast/extensions/spit-roast-pi.ts` | Register a lightweight status command in Pi Coder showing the active plugin version and loaded skill count. | Default-exported Pi extension factory registering `/spit-roast-info`. | None (stateless notification string). | Loaded by Pi via `plugins/spit-roast/package.json` `"pi.extensions"`. |
| Architecture & Governance Records | `CONTEXT.md`, `AGENTS.md`, `architecture-contract.yaml`, `docs/adr/`, `specs/` | Record canonical domain vocabulary, ADRs `0001`–`0007`, formal feature specs, and task plans outside the distributable package. | Markdown ADRs, JSON ADR index (`docs/adr/index.json`), and YAML architecture contract. | Architectural invariants and historical decision trail. | Read by maintainers, coding agents, and specification tests. |
| Specification Test Suite | `tests/test_spit_roast_spec.py` | Enforce ADR 0001/0002 boundaries, manifest validity, profile schemas, stage gating, `0644` file modes, relative links, and version parity. | Stdlib Python `unittest` runner (`python3 -m unittest discover -s tests -v`). | Expected contract invariants and validation assertions. | Local verification gate and GitHub Actions CI. |
| Reference Generator, Onboarding & Starlight Site | `scripts/gen_docs_reference.py`, `scripts/install-deps.sh`, `site/`, `.github/workflows/pages.yml` | Generate Markdown reference pages from live skill/stage/profile files, onboard optional workstation tools by tier, and publish the Astro/Starlight documentation site via GitHub Pages. | CLI generator (`python3 scripts/gen_docs_reference.py`), dependency doctor (`./scripts/install-deps.sh --check`), and `pnpm --dir site build`. | Generated reference pages under `site/src/content/docs/reference/` and static site build in `site/dist/`. | Maintainer runs and GitHub Actions Pages workflow. |

## Dependency Direction & Test Seams

```text
Harnesses (Hermes / Pi / Codex / Antigravity)
  └──► plugins/spit-roast/ (manifests, skills/, extensions/)
         └──► plugins/spit-roast/references/stages/*.md
                └──► Profile Resolution Chain (repo -> user -> Tier 2 packs -> references/languages/*.md)

Repository Root Tooling (outside distributable package per ADR 0001)
  ├──► tests/test_spit_roast_spec.py  ──reads──► plugins/spit-roast/, docs/adr/, specs/, site/, .github/
  └──► scripts/gen_docs_reference.py  ──reads──► plugins/spit-roast/{skills,references}/
                                      ──writes─► site/src/content/docs/reference/*.md
                                                   └──► site/ (Astro Starlight) ──► site/dist/ (GitHub Pages)
```

- **Strict one-way boundary:** Root tooling (`tests/`, `scripts/`, `site/`, `.github/`) reads `plugins/spit-roast/`, never the reverse. `plugins/spit-roast/` has zero dependency on Python, Node build scripts, or repository governance files.
- **Primary test seams:**
  1. `tests/test_spit_roast_spec.py` validates every JSON manifest, YAML frontmatter block, 6-section language profile, relative Markdown link, ADR index sync, file permission bit, and version parity string without external dependencies.
  2. `hermes plugins validate plugins/spit-roast` and `agy plugin validate plugins/spit-roast` verify live harness ingestion contracts.
  3. `python3 scripts/gen_docs_reference.py && pnpm --dir site build` verifies end-to-end reference extraction and Starlight static site compilation.

## Documentation Priority

Top five public surfaces to keep documented and accurate first:

1. **`plugins/spit-roast/extensions/spit-roast-pi.ts`** (`PiCommandContext`, `PiExtensionAPI`, and default extension export) — the only executable TypeScript source inside the distributable package; requires clean TSDoc.
2. **`plugins/spit-roast/skills/*/SKILL.md` & `skills/build-man/resources/*.md`** (`spit-roast`, `add-docstrings`, `build-docs`, `build-man`, `record-demos`) — the five public harness entrypoints and ecosystem-gated manpage runbooks exposed to every user.
3. **`plugins/spit-roast/references/language-profile-schema.md` & `references/languages/*.md`** — the dynamic Profile Resolution Chain and Tier 1 language contracts consumed at runtime and mirrored into the Starlight reference pages.
4. **`scripts/gen_docs_reference.py`** — the zero-dependency reference generator bridging live plugin definitions to `site/src/content/docs/reference/`.
5. **Root `README.md` & `site/src/content/docs/`** — the landing entrypoints explaining why `spit-roast` exists, how multi-harness installation works, and how Tier 2 extension packs extend language coverage.

## Open Questions & Excluded Paths

- **Excluded from docstring mutations and link/mode scans:** `.git/`, `.task-runner/`, `.worktrees/`, `__pycache__/`, `site/node_modules/`, `site/dist/`, `site/.astro/`, `assets/` binary images, and generated reference output under `site/src/content/docs/reference/` (regenerated via `scripts/gen_docs_reference.py` rather than hand-edited).
- **Open questions:** Whether future releases should include optional `record-demos` `.cast` fixtures inside `site/public/demos/` once deterministic terminal demo captures are authored for each harness.

## Handoff Note

`add-docstrings` reads this file when it exists to prioritize public symbols and respect excluded generated/build paths before proposing source edits.
