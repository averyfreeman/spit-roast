# Companion Tool Dependencies (`spit-roast`)

`plugins/spit-roast/` stays portable and skills-first with zero bundled runtime code (ADR 0002). Optional workstation tools power specific stages and are grouped by capability tier so you only install what you use.

## Capability Tiers

| Tier | Skills / Stages | Tools | Purpose |
| :--- | :--- | :--- | :--- |
| **`docs`** | `build-docs` | `node` (20+/24), `pnpm` | Build and preview Astro Starlight documentation sites locally |
| **`demos`** | `record-demos` | `asciinema`, `agg` | Record deterministic `.cast` terminal demos and render PNG/GIF posters |
| **`man`** | `build-man` | `mandoc` (macOS/BSD/Alpine) or `man-db` + `groff` (Linux) | Lint and preview Unix manual pages locally |
| **`gh`** | `publish-pages` | `gh` (GitHub CLI) | Inspect Pages status, manage issues, and verify deployment runs |
| **`linters`** *(optional)* | `add-docstrings` (per language profile) | `shellcheck`, `shfmt`, `ruff`, `go`, `cargo`, `typedoc` | Optional language-specific validation checks |

## Automated Onboarding (Repository Root)

When installing `spit-roast` from its canonical checkout (`$HOME/.agents/plugins/spit-roast`), run the repo-root onboarding script outside the distributable package:

```sh
./scripts/install-deps.sh --check              # read-only audit of installed vs. missing tools
./scripts/install-deps.sh --tier docs,demos    # install selected capability tiers (prompts first)
./scripts/install-deps.sh --tier all           # install all core tiers (docs, demos, man, gh)
```

Supported package managers: Homebrew (`brew` on macOS) and the top five Linux distribution package managers (`apt`, `dnf`, `pacman`, `apk`, `zypper`). Missing optional tools never block read-only discovery or source docstring edits — report any skipped checks honestly in the stage handoff.
