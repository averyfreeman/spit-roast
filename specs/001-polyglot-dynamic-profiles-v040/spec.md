# Specification 001: Polyglot Dynamic Language Profiles, Stage Gating & Tier 2 Extensions (`v0.4.0`)

## Overview

Redesign `spit-roast` from a hardcoded two-language (`rust`, `go`), nine-skill `v0.3.1` layout into a dynamically extensible polyglot documentation plugin (`v0.4.0`) that exposes only genuine user-facing entrypoints, discovers language profiles from the filesystem at runtime, ships five Tier 1 language profiles out of the box, supports Tier 2 extensions locally or via standalone pack repositories, and removes legacy `v0.1.0` technical debt.

Related Architecture Decision: [ADR 0006](../../docs/adr/0006-dynamic-language-profiles-stage-gating-and-tier2-extensions.md).

## User-Facing Skills vs. Gated Workflow Stages

### Exposed Skills (`plugins/spit-roast/skills/*/SKILL.md`)
Exactly four user-facing skills are exposed across Hermes, Pi Coder, Codex, and Antigravity CLI:

1. **`spit-roast`** *(replaces `get-started`)* — Full end-to-end documentation workflow; also supports invoking a single requested stage (such as read-only discovery or blueprint generation) and stopping cleanly afterward.
2. **`add-docstrings`** — Standalone source-level docstring pass with dynamic language discovery and confirmation.
3. **`build-docs`** — Astro/Starlight documentation site builder integrating each active language profile's native `doc_generators`, plus optional Pages publication and browser QA.
4. **`record-demos`** — Deterministic asciinema `.cast` terminal recordings with PNG posters.

### Gated Internal Stage Runbooks (`plugins/spit-roast/references/stages/*.md`)
Internal workflow checkpoints are relocated out of `skills/` so they do not clutter user menus or burn idle context tokens:

- `discover.md` — Read-only repository scan across the four-layer Profile Resolution Chain.
- `confirm-language.md` — Mandatory user confirmation checkpoint before any source edit.
- `extend-language.md` — Opt-in Tier 2 profile bootstrapper and pack scaffolder.
- `blueprint.md` — Optional read-only core-component map (`docs/blueprints/README.md`).
- `publish-pages.md` — Separate GitHub Pages artifact build and deployment workflow.
- `verify-site.md` — Optional host-browser responsive and accessibility check.

### Companion Plugin Handoff (`spec-bbq`)
Companion workflows (such as `spec-bbq:spec-driven-development`) that previously invoked `spit-roast:blueprint` should invoke **`spit-roast:spit-roast`** for a single-stage blueprint pass (which loads `plugins/spit-roast/references/stages/blueprint.md`, writes `docs/blueprints/README.md` with approval, and stops without starting docstring edits).

## Four-Layer Profile Resolution Chain & Bundled Profiles

Profiles are self-describing Markdown files with YAML frontmatter and six required sections (`language-profile-schema.md`), resolved in precedence order (highest wins on matching `id`):

1. `<target-repo>/.spit-roast/languages/*.md` (repository-local overrides)
2. `~/.config/spit-roast/languages/*.md` (user-local extensions)
3. `~/.agents/plugins/spit-roast-lang-*/languages/*.md` and sibling `spit-roast-lang-*` packs (`spit-roast-pack.json` contract)
4. `<plugin-root>/references/languages/*.md` (bundled Tier 1 profiles)

Bundled Tier 1 profiles:
- `rust.md` (`rustdoc`: `///`, `//!`)
- `go.md` (`godoc`: package & exported symbol comments, `pkgsite`)
- `typescript-javascript.md` (`TSDoc` default for `.ts`/`.tsx`/`.mts`/`.cts`, `JSDoc` for `.js`/`.jsx`/`.mjs`/`.cjs`, Astro/Starlight `docs/package.json` false-positive disambiguation, `typedoc` / `starlight-typedoc`)
- `python.md` (`PEP 257` preserving `Google`, `NumPy`, or `Sphinx-reST` style; defaulting to `Google`; `.venv/` / `__pycache__/` exclusions)
- `bash.md` (`shdoc` or structured `#` comments, read-only shebang inspection for extensionless scripts, strict shebang/`shellcheck` preservation)

## Functional Requirements

- **FR-1 (Dynamic Discovery):** `discover.md`, `confirm-language.md`, `add-docstrings`, and `build-docs` MUST discover and load language profiles dynamically via the Profile Resolution Chain rather than hardcoding a static subset of languages.
- **FR-2 (Docs-Site Disambiguation):** A `package.json` inside a documentation directory (`docs/`, `site/`, `website/`) containing static-site tooling (`astro`, `@astrojs/starlight`, `vitepress`, `docusaurus`, `nextra`) MUST be classified as documentation infrastructure, not primary TS/JS source code.
- **FR-3 (Read-Only Discovery & Confirmation Gate):** Discovery MUST never execute project scripts (including extensionless shell scripts inspected for shebangs), and no source write or profile installation may occur without explicit user confirmation.
- **FR-4 (Tier 2 Extensibility):** When an unprofiled language is detected, `discover.md` MUST report it honestly and offer `extend-language.md` to draft a schema-valid profile for `<target-repo>/.spit-roast/languages/`, `~/.config/spit-roast/languages/`, or a standalone `spit-roast-lang-<name>` pack repo.
- **FR-5 (Package & Governance Boundaries):** `plugins/spit-roast/` MUST contain zero MCP configs, hooks, Python runtime scripts, or governance/research files (ADR 0001 & ADR 0002).
- **FR-6 (Clean Validation & Hygiene):** All non-script files MUST have mode `0644`, all relative markdown links MUST resolve, `plugins/spit-roast/plugin.json` MUST omit unknown top-level fields (`logo`) so `hermes plugins validate` passes with zero warnings, and all manifests/READMEs/Pi shim MUST agree on version `0.4.0`.

## Acceptance Criteria

- `python3 -m unittest discover -s tests -v` passes all specification, profile schema, stage gating, boundary, link, and version-parity tests.
- `hermes plugins validate plugins/spit-roast` exits `0` with zero warnings.
- `agy plugin validate plugins/spit-roast` exits `0` reporting `skills 4`.
- `python3 /Users/avery/.agents/plugins/governor/governor.py verify` passes structural and unit-test verification for `spit-roast`.
