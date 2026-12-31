---
status: accepted
---

# Add `build-man` skill with ecosystem-gated `resources/`

Terminal applications and Unix CLI tools need local manual pages (`man` pages) alongside source docstrings and web documentation sites. However, Unix hosts split across two distinct manual ecosystems (`mandoc` on macOS, BSDs, and Alpine vs. `man-db` + GNU `groff` on Debian, Ubuntu, Fedora, Arch, and openSUSE), and stripped containers or minimal workstations may lack local linting tools altogether. Loading instructions for every manpage implementation and package manager unconditionally would inflate idle prompt context and push irrelevant platform flags onto the agent.

We decided:

1. **Expose `build-man` as the fifth user-facing skill** under `plugins/spit-roast/skills/build-man/SKILL.md`, acting as a peer output channel alongside `build-docs` (Starlight web sites) and `record-demos` (asciinema recordings).
2. **Gate host-specific runbooks under `plugins/spit-roast/skills/build-man/resources/`** so they load strictly on demand after read-only host discovery confirms the active ecosystem:
   - `resources/mandoc.md` for `mandoc` / BSD `man` hosts;
   - `resources/man-db.md` for Linux `man-db` / GNU `groff` hosts;
   - `resources/install-toolchain.md` as a contingency runbook loaded only when neither ecosystem's validation tools are present, covering the top five Linux package managers (`apt`, `dnf`, `pacman`, `apk`, `zypper`), macOS built-in `mandoc` + Homebrew (`brew`), and official `jgm/pandoc` GitHub Release archives while forbidding `curl | sh` and unverified third-party binaries.
3. **Default to semantic `mdoc(7)`** when authoring new man pages directly (natively supported by both `mandoc` and `man-db`/`groff` with zero build-time compiler), while preserving an existing repository's established format (`man(7)`, `scdoc`, `pandoc`, `clap_mangen`, `cobra/doc`).

This extends ADR 0005 (man pages consuming source-level docstrings) and ADR 0006 (progressive disclosure) while preserving ADR 0001 (package/governance separation) and ADR 0002 (skills-first, zero runtime/MCP inside `plugins/spit-roast/`).
