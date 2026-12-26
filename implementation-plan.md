# Implementation plan

This projection is derived from Matt-native context and ADR documents.

## Problem

A portable OpenAI plugin that seasons source code with language-specific docstrings and serves the result through GitHub Pages.

## Languages

go, rust

## Decisions

- [Keep the distributable package separate from repository governance](docs/adr/0001-keep-the-distributable-package-separate-from-repository-governance.md) — accepted
- [Use a skills-first plugin boundary for v1](docs/adr/0002-use-a-skills-first-plugin-boundary-for-v1.md) — accepted
- [Detect language profiles, then require confirmation before source writes](docs/adr/0003-detect-language-profiles-then-require-confirmation-before-source-writes.md) — accepted
- [Treat publication and homepage metadata as separate approvals](docs/adr/0004-treat-publication-and-homepage-metadata-as-separate-approvals.md) — accepted
- [Use a docstring-first boundary with minimal context requirements](docs/adr/0005-docstring-first-boundary-and-minimal-context.md) — accepted
