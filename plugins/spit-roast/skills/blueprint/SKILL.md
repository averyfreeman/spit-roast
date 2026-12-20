---
name: blueprint
description: Create a read-only core-component blueprint that shows where the system starts and which public surfaces to document first.
---

# Blueprint

Use this skill before a spec, before `add-docstrings`, or when the user asks for a component map.

## When to use

Use this skill when the user wants a component map or needs a priority order for docstring work.

## Procedure

1. Read the repository root, source files, and whatever repository instructions exist. Treat `AGENTS.md`, `README.md`, `CONTEXT.md`, `docs/adr/`, and existing specs as optional context. Do not require them.
2. Do not execute project scripts.
3. Get approval before you create `docs/blueprints/`.
4. Write `docs/blueprints/README.md` with:
   - Purpose in two or three sentences.
   - Core components table: name, path, responsibility, public interface, data owned, entry points.
   - Dependency direction and test seams.
   - Documentation priority: the top five public symbols or modules to document first.
   - Open questions and excluded generated, vendored, fixture, and build paths.
   - Handoff: `spec-bbq` plans and `add-docstrings` read this file when it exists.
5. Report the output path and any missing evidence.

## Boundaries

- Read only. Write only `docs/blueprints/README.md`.
- Never invent behavior.
- Keep secrets and unredacted credentials out of the blueprint.
- A missing optional context file never blocks this skill.
