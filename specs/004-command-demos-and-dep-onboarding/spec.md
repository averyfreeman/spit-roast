# Specification 004: Merged Terminal-App Command+Demo Layout & Dependency Onboarding (`v0.7.0`)

## Overview

Extend `spit-roast` with:
1. A gated terminal-application layout resource (`plugins/spit-roast/skills/record-demos/resources/terminal-app-command-demos.md`) referenced by `record-demos` and `build-docs` that merges terminal demos and command definitions onto one unified Command Reference page for CLI/terminal repositories — placing a compact, dynamically-resizable `asciinema-player` (`fit: 'width'`) on the **left** and the written command + sub-argument/flag definition on the **right** (stacking cleanly on narrow viewports), eliminating a separate disconnected Demos section.
2. A capability-to-tool dependency matrix (`plugins/spit-roast/references/dependencies.md`) and a repo-root interactive/tiered onboarding script (`scripts/install-deps.sh`) supporting Homebrew (macOS) and the top 5 Linux package managers (`apt`, `dnf`, `pacman`, `apk`, `zypper`) while keeping `plugins/spit-roast/` strictly compliant with ADR 0001 & ADR 0002.

## Functional Requirements

- **FR-1 (Gated Terminal-App Command+Demo Resource):** Add `plugins/spit-roast/skills/record-demos/resources/terminal-app-command-demos.md` scoped strictly to terminal/CLI applications, defining compact recording geometry (`--cols 72 --rows 14`), responsive split-pane `<CommandDemo>` Astro/Starlight markup (**left:** resizable `asciinema-player` with `fit: 'width'` + PNG poster fallback; **right:** written command, sub-arguments, flags, and exit codes), and zero separate Demos section.
- **FR-2 (Skill Routing):** Reference `resources/terminal-app-command-demos.md` from `record-demos/SKILL.md` and `build-docs/SKILL.md` (loading on demand only for terminal applications).
- **FR-3 (Dependency Matrix & Repo-Root Installer):** Add `plugins/spit-roast/references/dependencies.md` (scanner-safe) and repo-root `scripts/install-deps.sh` (POSIX `/bin/sh`, mode `0755`, `--check`, `--dry-run`, `--tier docs,demos,man,gh,all`, `--yes`).
- **FR-4 (TDD & `v0.7.0` Release):** Extend `tests/test_spit_roast_spec.py` (verifying resource contracts, `sh -n` and `--check --dry-run` on `scripts/install-deps.sh`, `0.7.0` parity), refresh `docs/blueprints/README.md`, regenerate Starlight reference docs, build `site/`, merge, tag `v0.7.0`, and deploy GitHub Pages.
