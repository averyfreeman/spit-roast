---
name: build-man
description: Author, lint, and package Unix man pages (mdoc(7) or established repo formats) with read-only host discovery gating mandoc, man-db, and optional toolchain install resources.
---

# Build man pages

Use this skill when documenting a CLI tool, daemon, shell helper, library, or file format as Unix manual pages (`man(1)`–`man(8)`). Keep man-page authoring separate from source docstring edits and separate from web documentation site builds.

## 1. Read-only host & repository discovery

Run read-only discovery before proposing edits or loading any platform resource file:

1. **Discover the host manpage ecosystem** without installing or modifying anything:
   - Inspect OS (`uname -s`) and available binaries (`command -v man mandoc groff nroff col tbl scdoc pandoc go-md2man lexgrog`).
   - Identify the active implementation by checking `man --version 2>&1` (GNU `man-db` prints `man 2.x...`; macOS/BSD `man` rejects `--version`) and `mandoc -V 2>&1`.
2. **Inspect the target repository** (read-only):
   - Check for existing man pages or sources (`man/`, `docs/man/`, `*.[1-8]`, `*.scd`, `*.mdoc`, `*.1.md`) and packaging files (`Makefile`, `flake.nix`, `package.nix`, `Cargo.toml`, `pyproject.toml`, Homebrew formulas).
   - Read source docstrings, CLI `--help` definitions, `README.md`, `specs/`, and active language profiles via [language-profile-schema.md](../../references/language-profile-schema.md) to map every real subcommand, flag, environment variable, file path, and exit code.
   - Never run untrusted project build scripts during discovery.

## 2. Load ONLY the matching gated resource

Do **not** read every file under `resources/` up front. After Step 1 identifies the host ecosystem, load **only** the matching runbook:

- **`mandoc` / BSD `man` host** (macOS, FreeBSD/OpenBSD/NetBSD, Alpine, or any host with `mandoc` as primary manual renderer): read [resources/mandoc.md](resources/mandoc.md).
- **`man-db` / GNU `groff` host** (Debian, Ubuntu, Fedora, RHEL/Rocky, Arch, openSUSE, or any host where `man --version` reports `man-db` with `groff`): read [resources/man-db.md](resources/man-db.md).
- **Neither `mandoc` nor `man-db`/`groff` validation tools detected** (minimal containers or stripped workstations): read [resources/install-toolchain.md](resources/install-toolchain.md) only if the user wants to install local linting/preview tools; otherwise author cleanly and report skipped linter checks.

If both `mandoc` and `groff` are installed on the host, load the primary host ecosystem resource first and optionally cross-check against the secondary linter.

## 3. Confirm scope before writing

Before creating or modifying any man page or packaging file, confirm with the user:

- Target manual section(s) (typically `1` for user commands, `3` for libraries, `5` for config/file formats, `7` for conventions, `8` for admin commands).
- Output path(s) (e.g., `man/man1/<name>.1` or matching the repository's existing layout).
- Authoring format:
  - **Default for new pages:** direct semantic **`mdoc(7)`** (`.Dd`, `.Dt`, `.Os`, `.Sh`, `.Nm`, `.Nd`, `.Fl`, `.Ar`, `.Op`, `.Bl`/`.El`, `.Xr`, `.Ev`, `.Pa`) — requires zero external build-time compiler and renders natively on both `mandoc` and `man-db`/`groff`.
  - **Preserve established formats:** if the repository already uses `man(7)`, `scdoc` (`*.scd`), `pandoc`, `asciidoctor`, `clap_mangen`, or `cobra/doc`, keep that pipeline unless the user explicitly asks to migrate.

## 4. Authoring & portability contract

- Include standard Unix sections in canonical order as applicable: `NAME`, `SYNOPSIS`, `DESCRIPTION`, `COMMANDS` / `OPTIONS`, `ENVIRONMENT`, `FILES`, `EXIT STATUS`, `EXAMPLES`, `DIAGNOSTICS`, `SEE ALSO`, `AUTHORS`.
- Ensure the `NAME` section has a single concise `name - one-line summary` line so `apropos(1)`, `whatis(1)`, `makewhatis(8)`, and `lexgrog(1)` index it cleanly.
- Document only real flags, subcommands, defaults, environment variables, and exit codes verified in source code or specs. Never invent behavior.
- Keep markup portable across both `mandoc` and `man-db`/`groff`: avoid GNU-only groff extensions, hard-coded terminal escapes, and broken cross-references.
- Offer (with separate confirmation) packaging install hooks for `share/man/man<N>/` (e.g., `Makefile`, `package.nix`, or installer script) rather than mutating build files silently.

## 5. Validate & hand off

Validate every written page using the exact linter and plain-text preview commands from the loaded ecosystem resource (`mandoc` or `man-db`). End with:

- Files created or updated and detected host manpage ecosystem;
- Exact lint and render commands run (and any skipped checks with reason);
- Packaging or installation notes (`MANPATH`, `share/man/man<N>/`);
- Next safe action (such as linking man pages in [build-docs](../build-docs/SKILL.md) or recording terminal examples with [record-demos](../record-demos/SKILL.md)).
