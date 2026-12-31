---
id: bash
display_name: Bash / POSIX Shell
languages: [bash, sh, shell]
tier: 1
manifests: [.shellcheckrc, .shfmt.toml]
extensions: [.sh, .bash]
shebangs: [bash, sh]
doc_formats: [shdoc, structured-comments]
default_doc_format: shdoc
doc_generators: [shdoc]
---

# Bash / POSIX Shell Profile

## Discovery signals

- File extensions: `*.sh`, `*.bash`.
- Extensionless scripts: inspect the first line **read-only** for `#!/usr/bin/env bash`, `#!/bin/bash`, `#!/usr/bin/env sh`, or `#!/bin/sh` under `bin/`, `scripts/`, `lib/`, or repository root. **Never execute scripts during discovery.**
- Supporting markers: `.shellcheckrc`, `*.bats` test suites (`test/`, `tests/`), `Makefile` or `justfile` targets invoking scripts, and existing `shdoc` tags (`# @description`, `# @arg`, `# @exitcode`).

## Default exclusions

- `vendor/`, third-party `bats` submodules (`test/bats/`, `test/test_helper/`), generated shell completion files (`completions/` when tool-generated), `.git/hooks/`, and `.git/`.
- Exclude `*.bats` test files and throwaway CI one-liners unless explicitly opted in.

## Public surface

- Top-of-file script header comments immediately below the shebang (script purpose, invocation/usage, required environment variables, dependencies, and exit codes).
- CLI entrypoints (`main`, `usage`, subcommand dispatchers) and sourced library functions.
- Treat leading-underscore functions (`_helper`, `_internal`) as private unless explicitly opted in.

## Confirmation questions

- Which script directories or library files are in scope (and should extensionless `bin/` commands be included)?
- Confirm comment style: **`shdoc` annotations** (`# @description`, `# @arg`, `# @option`, `# @env`, `# @stdout`, `# @stderr`, `# @exitcode`, `# @example`) for Markdown generation, or **plain structured `#` comment blocks**?
- Should scripts remain strictly POSIX `sh` compatible where `#!/bin/sh` is used?

## Docstring idioms

- **Never modify, move, or precede the shebang line (`#!...`)** on line 1, and preserve `set -euo pipefail` (or equivalent strict-mode lines) and `# shellcheck disable=...` directives immediately attached to their target lines.
- **File header:** Place a concise header block right below the shebang documenting purpose, usage, required environment variables, and exit codes.
- **`shdoc` format (default when confirmed):** Place `# @description ...`, `# @arg $1 string ...`, `# @env VAR ...`, `# @stdout ...`, `# @exitcode 0 ...`, and `# @example` directly above each public function or script header.
- **Structured comments format:** Use clear `#` blocks immediately above each function describing purpose, positional arguments, globals/env vars read or mutated, and exit codes.
- Document exit codes, external binary dependencies (`jq`, `curl`, `awk`), and side effects only when evidenced in the script or tests.

## Validation and docs bridge

- Built-in syntax check (always available): `bash -n <script>` for Bash scripts, `sh -n <script>` for POSIX `#!/bin/sh` scripts.
- Optional repository/local checks when installed: `shellcheck <scripts>`, `shfmt -d <scripts>`, and `bats <tests>`.
- Docs bridge: `shdoc < script.sh > docs/reference/script.md` (when installed) generates Markdown API documentation that drops cleanly into an Astro/Starlight reference section.
