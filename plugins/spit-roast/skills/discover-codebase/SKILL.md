---
name: discover-codebase
description: Read a repository without mutating it, identify language profiles and documentation roots, and report evidence, confidence, and exclusions before source edits.
---

# Discover the codebase

Use this skill before docstring generation or when the user asks which language a repository uses. This pass is read-only.

## Inspect

Start at the repository root and inspect tracked files, directory shape, and small, relevant manifests. Look for language and workspace evidence such as `Cargo.toml`, `Cargo.lock`, `go.mod`, `go.work`, `package.json`, lockfiles, build files, source extensions, package comments, Rust modules, Go packages, and existing documentation configuration. Check `.gitignore` and repository instruction files before interpreting the layout.

Use file names, extensions, manifests, imports, build targets, and existing docs as evidence. Do not execute arbitrary project scripts during discovery. A build script can have side effects and is not proof of a language by itself.

## Classify

For every candidate, report:

- language and profile name;
- likely source roots and representative paths;
- evidence observed and its strength;
- confidence: high, medium, or low;
- public-symbol conventions and existing documentation style;
- generated, vendored, fixture, example, and test paths;
- paths explicitly excluded from later writes and why.

Give Rust and Go first-class profiles in v1. Rust evidence includes manifests, crates, modules, `///` or `//!` docs, and Rust workspace structure. Go evidence includes modules, packages, exported identifiers, package comments, and `go.work` workspaces. Report other languages as detected candidates or unsupported profiles; do not pretend they have been fully analyzed.

## Exclusions and safety

Assume `target/`, `vendor/`, `node_modules/`, `dist/`, `build/`, coverage output, generated directories, lockfile caches, and `.git/` are excluded unless the user explicitly names a safe exception. Treat generated markers, vendored headers, and tool-owned files as evidence for exclusion rather than invitations to edit.

Look for obvious credentials and private data without copying them into the report. If a candidate path contains secrets or sensitive material, describe the path category without printing the value.

## Output

Return a concise discovery report with a candidate table, a proposed default profile, confidence, exclusions, and the exact confirmation needed next. Do not modify source, documentation, workflows, Git configuration, repository metadata, or the working tree during this skill.

