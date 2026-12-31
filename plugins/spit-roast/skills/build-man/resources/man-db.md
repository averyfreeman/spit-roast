# Gated Resource: `man-db` & GNU `groff` Ecosystem (Linux)

Load this file **only** after host discovery confirms `man --version` reports `man-db` and/or GNU `groff` is installed as the host manual renderer.

## Detection signals

- `man --version` succeeds and identifies `man` from `man-db` (common on Debian, Ubuntu, Fedora, RHEL/Rocky, Arch, Manjaro, and openSUSE), **and/or**
- `command -v groff` succeeds.

## Validation & preview commands

1. **GNU `groff` warning lint (mandatory when `groff` is present):**
   - For `mdoc(7)` pages:
     ```sh
     groff -ww -z -mdoc -Tutf8 man/man1/<name>.1
     ```
   - For `man(7)` pages:
     ```sh
     groff -ww -z -man -Tutf8 man/man1/<name>.1
     ```
   - Confirm zero stderr warnings (`-ww` enables all warnings; `-z` suppresses formatted output so only diagnostics appear).
2. **`apropos` / `whatis` `NAME`-section check (when `lexgrog` is available):**
   ```sh
   lexgrog man/man1/<name>.1
   ```
   - Confirm `lexgrog` exits `0` and prints the exact expected `name - summary` line.
3. **Plain-text layout verification at 80 columns:**
   ```sh
   MANWIDTH=80 man -l man/man1/<name>.1 | col -b
   ```
4. **Interactive local preview:**
   ```sh
   man -l man/man1/<name>.1
   ```
5. **Optional `mandoc` strict cross-lint (when `mandoc` is also installed on Linux):**
   ```sh
   mandoc -Tlint -Wstyle man/man1/<name>.1
   ```

## Local installation & indexing

- User-local install path: `${XDG_DATA_HOME:-$HOME/.local/share}/man/man<N>/<name>.<N>` (verify discovery with `manpath`).
- System/prefix install path: `<prefix>/share/man/man<N>/<name>.<N>` (commonly `/usr/local/share/man/man1/`).
- Refresh the `man-db` index after installing to a `MANPATH` root: `mandb -u` (user) or `mandb` with system privileges.

## Cross-compatibility for macOS / BSD / Alpine `mandoc` consumers

Even when validating on Linux `man-db`, keep pages portable for `mandoc`:

- Prefer standard semantic `mdoc(7)` macros (or portable `man(7)` without GNU-only groff extensions like `.EX`/`.EE` workarounds or custom `.de` macros that fail strict `mandoc -Tlint`).
- Do not rely on `groff`-specific registers or raw `\m[...]` color escapes inside man pages.
- Avoid unescaped leading dots `.` or apostrophes `'` at the start of prose lines (escape with `\&.` or `\&'`).
- Keep `NAME` free of nested formatting macros that break `makewhatis(8)`.
