# Agent Directives (`spit-roast`)

Project-wide conventions for coding agents working in this repository.

## Core Architecture & Vocabulary
- Canonical domain terminology lives in [CONTEXT.md](CONTEXT.md). Keep all new skills, profiles, specs, and docs aligned with those terms.
- Architecture Decision Records live in [docs/adr/](docs/adr/):
  - [0001-keep-the-distributable-package-separate-from-repository-governance.md](docs/adr/0001-keep-the-distributable-package-separate-from-repository-governance.md)
  - [0002-use-a-skills-first-plugin-boundary-for-v1.md](docs/adr/0002-use-a-skills-first-plugin-boundary-for-v1.md)
  - [0003-detect-language-profiles-then-require-confirmation-before-source-writes.md](docs/adr/0003-detect-language-profiles-then-require-confirmation-before-source-writes.md)
  - [0004-treat-publication-and-homepage-metadata-as-separate-approvals.md](docs/adr/0004-treat-publication-and-homepage-metadata-as-separate-approvals.md)
  - [0005-docstring-first-boundary-and-minimal-context.md](docs/adr/0005-docstring-first-boundary-and-minimal-context.md)
  - [0006-dynamic-language-profiles-stage-gating-and-tier2-extensions.md](docs/adr/0006-dynamic-language-profiles-stage-gating-and-tier2-extensions.md)
  - [0007-add-build-man-skill-with-ecosystem-gated-resources.md](docs/adr/0007-add-build-man-skill-with-ecosystem-gated-resources.md)
- Formal feature specifications live in `specs/`.
- The distributable plugin package lives strictly under `plugins/spit-roast/`:
  - User-facing skills live under `plugins/spit-roast/skills/` (with optional skill-local progressive-disclosure guides under `skills/<skill>/resources/`).
  - Gated internal workflow stage runbooks live under `plugins/spit-roast/references/stages/`.
  - Dynamically discovered Tier 1 language profiles live under `plugins/spit-roast/references/languages/`.
  - Repository governance, ADRs, `specs/`, `PLAN.md`, and `tests/` stay at the repository root and must never be copied into `plugins/spit-roast/`.
- Keep `docs/adr/index.json` and `architecture-contract.yaml` aligned with `docs/adr/*.md` whenever architecture decisions change.

## Toolchain & Verification Gates
- Keep `plugins/spit-roast/` strictly skills-first and portable: no MCP server, app reference, lifecycle hook, or Python runtime belongs inside `plugins/spit-roast/`.
- Keep repository specification tests in `tests/` using stdlib-only Python `unittest` (no third-party Python dependencies).
- Keep all non-script tracked files at mode `0644` (no stray executable bits).
- Never hardcode a static subset of languages inside `SKILL.md` or `references/stages/*.md`; resolve language profiles dynamically via the Profile Resolution Chain in `plugins/spit-roast/references/language-profile-schema.md`.
- Before claiming any task complete, run and confirm zero errors (and zero Hermes warnings):
  ```bash
  python3 -m unittest discover -s tests -v && hermes plugins validate plugins/spit-roast && agy plugin validate plugins/spit-roast
  ```

## Mandatory Task, Worktree, Merge & Semver Release Workflow
All feature work, skill/profile additions, governance updates, and bug fixes in this repository MUST follow this workflow:
1. **Plan & Ticket (`/task-runner:to-tickets`):** Slice approved work into dependency-ordered vertical-slice tasks in `specs/<NNN>-<slug>/tasks.md` (`### Task N:` blocks) and publish matching GitHub issues (`gh issue create`) in dependency order for a complete public audit trail.
2. **Isolate (Git Worktree):** Create a dedicated git worktree and branch before editing code:
   ```bash
   git worktree add .worktrees/feat-<slug> -b feat/<slug>
   ```
3. **Execute (`/task-runner:run-tasks`):** Initialize and execute the queue task-by-task inside the worktree using `task_queue.py` with TDD verification (`python3 -m unittest discover -s tests -v && hermes plugins validate plugins/spit-roast && agy plugin validate plugins/spit-roast`) and atomic commits per task.
4. **Merge & Clean Up:** Once all tasks and verification gates pass, fast-forward merge the feature branch back into `main` and remove the temporary worktree and feature branch.
5. **Release Tagging (Conventional Semver):** Tag releases on `main` using annotated conventional semver (`vMAJOR.MINOR.PATCH` — `PATCH` for bugfixes/small polish, `MINOR` for new features):
   ```bash
   git tag -a vX.Y.Z -m "Release vX.Y.Z: <concise summary>"
   git push origin main --tags
   ```
6. **Close Audit Trail:** Close all corresponding GitHub issues referencing the merged commit and release tag.
