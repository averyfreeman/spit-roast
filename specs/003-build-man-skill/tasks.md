# Tasks: Specification 003 (`build-man` Skill & `v0.6.0` Release)

**Input**: `specs/003-build-man-skill/spec.md`

## Verification Gate (Every Task)

```bash
python3 -m unittest discover -s tests -v && hermes plugins validate plugins/spit-roast && agy plugin validate plugins/spit-roast
```

### Task 1: Spec 003, ADR 0007, Governance Sync & Failing TDD Tests
- **Files**: `specs/003-build-man-skill/{spec.md,tasks.md}`, `docs/adr/0007-add-build-man-skill-with-ecosystem-gated-resources.md`, `docs/adr/index.json`, `architecture-contract.yaml`, `CONTEXT.md`, `AGENTS.md`, `tests/test_spit_roast_spec.py`
- **Done When**: ADR 0007 and governance records are synced and new `build-man` TDD tests exist and fail for the expected missing-skill reason before implementation.

### Task 2: Implement `build-man` Skill, Gated `resources/` & Workflow Routing
- **Files**: `plugins/spit-roast/skills/build-man/SKILL.md`, `plugins/spit-roast/skills/build-man/resources/{mandoc.md,man-db.md,install-toolchain.md}`, `plugins/spit-roast/skills/spit-roast/SKILL.md`, `plugins/spit-roast/skills/build-docs/SKILL.md`
- **Done When**: All new `build-man`, gated-resource, and routing assertions pass, and both `hermes` and `agy` validate `skills 5`.

### Task 3: Manifests, Pi Shim (`0.6.0`), READMEs, Blueprint & Reference Generator
- **Files**: `plugins/spit-roast/{plugin.json,.codex-plugin/plugin.json,package.json,README.md}`, `plugins/spit-roast/extensions/spit-roast-pi.ts`, `README.md`, `docs/evaluation-matrix.md`, `docs/blueprints/README.md`, `scripts/gen_docs_reference.py`
- **Done When**: Full `v0.6.0` parity tests, blueprint updates, and `python3 scripts/gen_docs_reference.py` pass cleanly.

### Task 4: Update & Build Astro Starlight Documentation Site
- **Files**: `site/src/content/docs/reference/*.md`, `site/src/content/docs/{index.mdx,guides/getting-started.md,guides/workflow-stages.md,architecture/blueprint.md,architecture/adrs.md}`
- **Done When**: `python3 scripts/gen_docs_reference.py && pnpm --dir site build` and full plugin validation pass with zero errors.

### Task 5: Merge, Tag `v0.6.0`, Push, Verify Pages Deploy & Close Issues
- **Done When**: `feat/build-man` is fast-forward merged into `main`, worktree/branch removed, `v0.6.0` pushed, `.github/workflows/pages.yml` succeeds, and all corresponding GitHub issues are closed.
