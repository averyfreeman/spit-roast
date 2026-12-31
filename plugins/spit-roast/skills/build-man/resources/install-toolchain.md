# Gated Contingency Resource: Installing Manpage Tooling

Load this file **only** when read-only host discovery finds **neither** `mandoc` nor `man-db`/`groff` validation tools on the host.

> **Mandatory approval gate:** Never execute any package manager command or binary download without explicit user confirmation first. Authoring `mdoc(7)` or `man(7)` directly requires **zero external build-time compiler** — if the user prefers not to install local tools, finish authoring cleanly and report validation checks as skipped.

## 1. Top 5 Linux distribution package managers

Present only the command matching the detected distribution (`/etc/os-release` or available package manager). System-wide package installation requires appropriate elevated privileges and explicit user confirmation:

| Distribution family | Package manager | Packages & install command | Notes |
| :--- | :--- | :--- | :--- |
| **Debian / Ubuntu** | `apt` | `apt-get update && apt-get install -y man-db groff mandoc` | Installs both `man-db`/`groff` and `mandoc` for strict `-Tlint` cross-checking. |
| **Fedora / RHEL / Rocky** | `dnf` | `dnf install -y man-db groff-base mandoc` | Add `groff` if full macro/device support beyond `groff-base` is needed. |
| **Arch / Manjaro** | `pacman` | `pacman -S --needed man-db groff mandoc` | Installs both ecosystems for local cross-validation. |
| **Alpine Linux** | `apk` | `apk add mandoc mandoc-apropos` | Alpine's native ecosystem is `mandoc`. |
| **openSUSE** | `zypper` | `zypper install -y man groff mandoc` | Installs `man-db`, GNU `groff`, and `mandoc`. |

## 2. macOS (built-in `mandoc` + Homebrew)

- macOS already ships `/usr/bin/man` (BSD/`mandoc`), `/usr/bin/mandoc`, and `/usr/bin/col` out of the box — **no install is required** for `mandoc` authoring and linting.
- Optional **Homebrew** (`brew`) additions for Linux `man-db` cross-linting or Markdown-to-man conversion:
  ```sh
  brew install groff          # optional: GNU groff -ww -z cross-linting
  brew install mandoc         # optional: newer upstream mandoc
  brew install scdoc          # optional: only if target repo uses *.scd
  brew install pandoc         # optional: only if target repo compiles Markdown -> man(7)
  ```

## 3. Optional precompiled online binary (strictly scoped)

- **No official precompiled standalone binaries exist** on GitHub Releases for `mandoc`, GNU `groff`, `scdoc` (source-only on SourceHut), or `go-md2man` (installed via `go install` or OS packages).
- **Only if** the target repository requires Markdown-to-`man(7)` generation on a host without a package manager, the one low-friction official binary option is **`jgm/pandoc`** from official GitHub Releases (`https://github.com/jgm/pandoc/releases`), which publishes static Linux tarballs (`pandoc-<ver>-linux-amd64.tar.gz`, `linux-arm64.tar.gz`) and macOS archives (`pandoc-<ver>-macOS.zip`).
- **Security policy:**
  - **Never** pipe remote downloads directly into a shell interpreter.
  - **Never** download unofficial third-party precompiled `groff`, `mandoc`, or `scdoc` binaries from unverified mirrors.
  - Always verify release URLs come directly from the official upstream repository and require explicit user confirmation before downloading or extracting anything.

## 4. Next step after installation

Once the user approves and installs tooling, re-run host discovery and switch to [mandoc.md](mandoc.md) or [man-db.md](man-db.md) to lint and preview the generated manual pages.
