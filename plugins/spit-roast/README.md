# Spit-Roasted Project Documentation (`spit-roast`)

Spit-Roasted Project Documentation (`v0.3.1`) helps coding agents (**Hermes Agent**, **Pi Coder**, **Codex**, and **Antigravity CLI / IDE**) make a repository easier to read, easier to teach, and easier to share. It starts with a quiet inspection, asks which language profile is actually wanted, and only then adds source docstrings.

## What is included

- Read-only repository and language discovery.
- Rust and Go confirmation profiles, with room for later languages.
- Optional `blueprint` output at `docs/blueprints/README.md`.
- Reviewable, idiomatic docstring changes that avoid generated and vendored code.
- Astro/Starlight-style documentation-site guidance with a custom landing page and useful navigation.
- Deterministic terminal demonstrations using self-hosted `.cast` recordings and PNG posters.
- GitHub Pages build, artifact, and deployment guidance.
- Optional responsive browser verification that reports limitations without blocking the core work.
- Optional repository instruction, ADR, spec, and blueprint context reads.

## What is intentionally not included

Version 0.3.1 does not bundle an MCP server, app reference, or lifecycle hook. The plugin can still use host-provided browser and GitHub capabilities when they are available, but those capabilities are not silently assumed.

## A safe default

Ask for discovery first when the repository is unfamiliar. A good first prompt is: “Discover this repository’s language profiles and propose a docstring and documentation-site plan without changing files.” Once the profile is confirmed, the rest of the workflow can be staged as small, inspectable pieces.

