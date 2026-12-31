# Stage: Blueprint

Use this optional read-only stage before `add-docstrings` when a repository benefits from a component map or a prioritized order for documenting public surfaces.

## Procedure

1. Read the repository root, source files, and any existing repository instructions. Treat `AGENTS.md`, `README.md`, `CONTEXT.md`, `docs/adr/`, and existing specs as optional context; never require them.
2. Do not execute project scripts.
3. Ask for approval before creating `docs/blueprints/`.
4. Write `docs/blueprints/README.md` with:
   - Purpose in two or three sentences.
   - Core components table: name, path, responsibility, public interface, data owned, entry points.
   - Dependency direction and test seams.
   - Documentation priority: the top five public symbols or modules to document first.
   - Open questions and excluded generated, vendored, fixture, and build paths.
   - Handoff note: `add-docstrings` reads this file when it exists.
5. Report the output path and any missing evidence.

## Boundaries

- Write only `docs/blueprints/README.md`; never mutate source code during this stage.
- Never invent behavior or copy credentials/secrets into the blueprint.
- A missing optional context file never blocks this stage.
