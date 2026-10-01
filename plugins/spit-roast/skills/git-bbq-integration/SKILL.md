---
name: git-bbq-integration
description: Respect Git BBQ context, ADRs, and approval-gated Git habits when a target repository uses them, without making Git BBQ a hard dependency.
---

# Work with Git BBQ context

Use this skill when the target repository contains `AGENTS.md`, `CONTEXT.md`, `CONTEXT-MAP.md`, `docs/adr/`, `.gitbbq-manifest.yaml`, `.githabits.yaml`, or related Git BBQ files.

Read applicable project instructions and durable decisions before proposing a mutation. Run a read-only assessment or plan before a Git BBQ change when the repository's tooling supports it. Respect existing ownership, branch, commit, tag, remote, and push rules; do not rewrite the repository's governance to make the plugin convenient.

The policy in this project is autonomous by default with a `main` branch, conventional commits, SemVer tags beginning at `v0.1.0`, and a public GitHub remote named `origin`. “Autonomous” enables the policy actions; it does not bypass host approval, authentication, or safety checks. Remote creation and pushes remain separate approval-gated operations. Never force-push, expose credentials, delete shared history, or stage unreviewed paths.

Periodic tagging means deliberate, reviewed release milestones. `.githabits.yaml` is not a time-based scheduler. A release skill or human should choose a SemVer milestone after validation, then record the tag and release notes.

If Git BBQ is absent, follow the target repository's own instructions and keep the workflow useful. Integration is a courtesy layer, not a prerequisite for discovery, docstring seasoning, site generation, or Pages preparation.

