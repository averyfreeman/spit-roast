---
title: Getting Started
description: Install Spit-Roast in Hermes Agent, Pi Coder, Codex CLI, or Antigravity and run your first safe read-only discovery pass.
---

Spit-Roast is a skills-first plugin package located at `plugins/spit-roast/` inside the repository. Clone the repository once under `$HOME/.agents/plugins/spit-roast` and connect it to whichever coding harnesses you use.

## Clone the repository

```bash
git clone https://github.com/averyfreeman/spit-roast.git "$HOME/.agents/plugins/spit-roast"
```

## Install in your harness

### Hermes Agent

```bash
ln -s "$HOME/.agents/plugins/spit-roast/plugins/spit-roast" "$HOME/.hermes/plugins/spit-roast"
hermes plugins enable spit-roast
hermes plugins validate "$HOME/.agents/plugins/spit-roast/plugins/spit-roast"
```

### Pi Coder (`pi`)

```bash
pi install "$HOME/.agents/plugins/spit-roast/plugins/spit-roast"
```

Pi loads all five user-facing skills and registers the `/spit-roast-info` command shim (`plugins/spit-roast/extensions/spit-roast-pi.ts`).

### OpenAI Codex CLI (`codex`)

Register the repository through [plugin-governor](https://github.com/averyfreeman/plugin-governor) or add the repo-local marketplace entry at `.agents/plugins/marketplace.json` with `codex plugin marketplace add`.

### Antigravity CLI (`agy`) and IDE

```bash
ln -s "$HOME/.agents/plugins/spit-roast/plugins/spit-roast" "$HOME/.gemini/config/plugins/spit-roast"
agy plugin enable spit-roast
agy plugin validate "$HOME/.agents/plugins/spit-roast/plugins/spit-roast"
```

## Install optional workstation dependencies

Spit-Roast keeps `plugins/spit-roast/` zero-runtime and skills-first, while providing a repo-root onboarding script to inspect and install optional companion tools (`node`/`pnpm`, `asciinema`/`agg`, `mandoc`/`groff`, `gh`) by capability tier:

```bash
cd "$HOME/.agents/plugins/spit-roast"
./scripts/install-deps.sh --check
./scripts/install-deps.sh --tier docs,demos,man,gh
```

## Safe first prompt

When opening an unfamiliar repository, start in read-only discovery mode:

> "Discover this repository's language profiles and propose a docstring and documentation-site plan without changing files."

The agent runs the `discover` stage without executing scripts or modifying source files. It returns a candidate table with detected profiles, source roots, confidence ratings, and default exclusions.

## Next steps

- Review the [Workflow Stages](../workflow-stages/) to see every checkpoint and approval gate.
- Read [Dynamic Language Profiles](../dynamic-profiles/) to learn how Tier 1 profiles and overrides resolve.
- Browse the generated [User-Facing Skills](../../reference/skills/) and [Tier 1 Language Profiles](../../reference/languages/) references.
