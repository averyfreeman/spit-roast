# Specification 003: `build-man` Skill with Ecosystem-Gated Resources (`v0.6.0`)

## Overview

Add a 5th user-facing skill, `build-man`, to `plugins/spit-roast/` for authoring, validating, and packaging Unix manual pages (`man` pages) for CLI and terminal applications. Host-specific guidance for `mandoc`, `man-db`, and missing-toolchain installation stays gated under `plugins/spit-roast/skills/build-man/resources/` and loads strictly on demand after read-only host discovery confirms the active manpage ecosystem. Refresh `docs/blueprints/README.md`, docstrings/TSDoc, `scripts/gen_docs_reference.py`, and the Astro Starlight documentation site, then release `v0.6.0` and deploy GitHub Pages.

Related Architecture Decisions:
- [ADR 0001](../../docs/adr/0001-keep-the-distributable-package-separate-from-repository-governance.md) — Keep the distributable package separate from repository governance.
- [ADR 0002](../../docs/adr/0002-use-a-skills-first-plugin-boundary-for-v1.md) — Keep `plugins/spit-roast/` skills-first with zero runtime or MCP server inside the package.
- [ADR 0005](../../docs/adr/0005-docstring-first-boundary-and-minimal-context.md) — Docstring-first boundary where man pages consume source-level descriptions.
- [ADR 0006](../../docs/adr/0006-dynamic-language-profiles-stage-gating-and-tier2-extensions.md) — Dynamic language profiles and progressive-disclosure stage gating.
- [ADR 0007](../../docs/adr/0007-add-build-man-skill-with-ecosystem-gated-resources.md) — Add `build-man` skill with ecosystem-gated `resources/`.

## Functional Requirements

- **FR-1 (Governance & ADR 0007):** Record ADR 0007 in `docs/adr/0007-add-build-man-skill-with-ecosystem-gated-resources.md`, sync `docs/adr/index.json` (`decision_count: 7`), `architecture-contract.yaml` (`revision: 3`), `CONTEXT.md` (**Building man pages** term), and `AGENTS.md`.
- **FR-2 (`build-man` Skill & Gated `resources/`):**
  - Add `plugins/spit-roast/skills/build-man/SKILL.md` performing read-only host manpage ecosystem discovery (`uname -s`, `command -v man mandoc groff nroff col tbl scdoc pandoc go-md2man`, `man --version` vs `mandoc -V`) and read-only repository inspection before any write.
  - Default to semantic `mdoc(7)` (portable to both `mandoc` and `man-db`/`groff` with zero build-time compiler) while preserving existing repository manpage formats (`man(7)`, `scdoc`, `pandoc`, `clap_mangen`, `cobra/doc`).
  - Gate host-specific references under `plugins/spit-roast/skills/build-man/resources/`:
    - `mandoc.md`: BSD/macOS/Alpine `mandoc` linting (`mandoc -Tlint`), `man ./`, `col -b`, and `man-db` cross-compatibility checks.
    - `man-db.md`: Linux `man-db`/`groff` linting (`groff -ww -z`), `man -l`, `lexgrog`, and `mandoc` cross-compatibility checks.
    - `install-toolchain.md`: Contingency install runbook loaded **only** when neither `mandoc` nor `man-db`/`groff` tooling is present; covers the top 5 Linux package managers (`apt`, `dnf`, `pacman`, `apk`, `zypper`), macOS built-in `mandoc` + Homebrew (`brew`), explicit user confirmation before any install command, and official `jgm/pandoc` GitHub Releases static binaries (forbidding `curl | sh` and unofficial binary mirrors).
  - Route `build-man` cleanly from `plugins/spit-roast/skills/spit-roast/SKILL.md` and cross-link from `plugins/spit-roast/skills/build-docs/SKILL.md`.
- **FR-3 (Strict TDD Specification Tests):** Extend `tests/test_spit_roast_spec.py` (written failing-first before implementation) to verify `EXPECTED_SKILLS` (5 skills), `build-man` frontmatter and gated resource contracts, ADR 0007 sync, `v0.6.0` parity, and `0644` file permissions.
- **FR-4 (Manifests, Pi Shim, Blueprint & Reference Generator):**
  - Bump version to `0.6.0` across `plugins/spit-roast/{plugin.json,.codex-plugin/plugin.json,package.json}`, `plugins/spit-roast/extensions/spit-roast-pi.ts` (`5 skills loaded`), `README.md`, `plugins/spit-roast/README.md`, and `docs/evaluation-matrix.md`, adding `manpages`, `mandoc`, `man-db`, `mdoc` keywords.
  - Refresh `docs/blueprints/README.md` with the 5-skill layout, `skills/build-man/resources/`, and ADR 0007.
  - Update `scripts/gen_docs_reference.py` (with up-to-date Python docstrings) to include `build-man` in `SKILL_ORDER` and enumerate any skill-local `resources/*.md` dynamically in `site/src/content/docs/reference/skills.md`.
- **FR-5 (Starlight Site, `v0.6.0` Release & Pages Deploy):**
  - Regenerate `site/src/content/docs/reference/*.md` and update hand-authored Starlight pages (`index.mdx`, `guides/getting-started.md`, `guides/workflow-stages.md`, `architecture/blueprint.md`, `architecture/adrs.md`).
  - Pass full verification (`unittest`, `gen_docs_reference.py`, `hermes plugins validate`, `agy plugin validate` reporting `skills 5`, `pnpm --dir site build`).
  - Fast-forward merge `feat/build-man` into `main`, remove worktree and branch, tag `v0.6.0`, push `origin main --tags`, verify GitHub Pages deployment, and close matching GitHub issues.

## Acceptance Criteria

- `python3 -m unittest discover -s tests -v` exits `0` with all new `build-man`, gated-resource, ADR 0007, and `0.6.0` tests passing.
- `hermes plugins validate plugins/spit-roast` exits `0` with zero warnings.
- `agy plugin validate plugins/spit-roast` exits `0` reporting `skills 5`.
- `python3 scripts/gen_docs_reference.py && pnpm --dir site build` exits `0`.
- Annotated tag `v0.6.0` is pushed on `main`, `.github/workflows/pages.yml` deploys successfully, and all spec issues are closed.
