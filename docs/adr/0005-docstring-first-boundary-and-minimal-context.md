---
status: accepted
---

# Use a docstring-first boundary with minimal context requirements

Spit-roast's primary job is to make source code readable at the definition site by adding accurate docstrings to the public surface. Documentation sites, Markdown exports, man pages, IDE hover text, and agent context consume that source-level description.

The plugin requires only a target repository root, read access to source and manifests, user approval before writes, and a confirmed language profile before `add-docstrings` edits source. Repository instructions, ADRs, specs, and `docs/blueprints/README.md` are optional reads when present.

We removed the standalone `git-bbq-integration` skill, `set-homepage`, and legacy Git BBQ repository scaffolding. Integration no longer fails because an optional file is missing. The blueprint and docstring skills are separate: `blueprint` is read-only and writes `docs/blueprints/README.md`; `add-docstrings` mutates source only after confirmation.
