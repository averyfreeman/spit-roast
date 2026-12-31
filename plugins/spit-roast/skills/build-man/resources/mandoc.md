# Gated Resource: `mandoc` Ecosystem (macOS, BSD, Alpine)

Load this file **only** after host discovery confirms `mandoc` is installed or `/usr/bin/man` is a BSD/`mandoc` implementation.

## Detection signals

- `command -v mandoc` succeeds (`mandoc -V` prints a version string), **or**
- `uname -s` is `Darwin`, `OpenBSD`, `FreeBSD`, `NetBSD`, or Alpine Linux (`apk`), and `man --version` fails with an illegal-option usage message (BSD `man`).

## Validation & preview commands

1. **Strict structural and style lint (mandatory when `mandoc` is present):**
   ```sh
   mandoc -Tlint -Wstyle man/man1/<name>.1
   ```
   - Fix all `ERROR` and `WARNING` diagnostics (`-Wwarning` minimum; aim for zero `-Wstyle` noise on new `mdoc(7)` pages).
2. **Plain-text layout verification (check line wrapping, flags, and spacing):**
   ```sh
   mandoc -Tutf8 -O width=80 man/man1/<name>.1 | col -b
   ```
   (Use `-Tascii` if UTF-8 output is not desired.)
3. **Interactive local preview via BSD/macOS `man`:**
   ```sh
   man ./man/man1/<name>.1
   ```
   > Note: macOS/BSD `man` requires a path containing `/` (`./...`) rather than the Linux `man-db` `-l` flag.
4. **Optional HTML preview (for quick cross-check without a site build):**
   ```sh
   mandoc -Thtml man/man1/<name>.1 > /tmp/<name>.1.html
   ```

## Local installation & indexing

- User-local install path: `${XDG_DATA_HOME:-$HOME/.local/share}/man/man<N>/<name>.<N>` (ensure `$HOME/.local/share/man` is on `MANPATH` or configured in `man.conf`).
- System/prefix install path: `<prefix>/share/man/man<N>/<name>.<N>`.
- Refresh local `whatis`/`apropos` database when supported: `makewhatis <manroot>`.

## Cross-compatibility for Linux `man-db` consumers

Even when validating on `mandoc`, verify these habits so Linux `man-db` / `groff` renders identically:

- Always provide `.Dd`, `.Dt NAME SECTION`, and `.Os` in exact order at the top of `mdoc(7)` files.
- Keep `.Nm` and `.Nd` cleanly formatted in `.Sh NAME` so Linux `lexgrog(1)` parses the summary without warnings.
- Avoid macOS-specific `.Os Darwin` hardcoding for portable Unix tools; use `.Os` (or project name/version) instead.
- If GNU `groff` is also installed (e.g., via Homebrew), run `groff -ww -z -mdoc man/man1/<name>.1` as an optional secondary cross-check.
