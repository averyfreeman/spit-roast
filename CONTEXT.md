# spit-roast

This context records the project vocabulary. Keep definitions precise and free of implementation details.

## Language

- **Spit-roasting** is the end-to-end workflow: inspect a repository, confirm or extend language profiles, add source docstrings, build a readable documentation site, and prepare safe publication evidence.
- **Language profile** is a self-describing YAML-frontmatter Markdown specification defining discovery signals, default exclusions, public surface, confirmation questions, docstring idioms, and validation/docs-generator bridges for a language or language family.
- **Profile Resolution Chain** is the four-layer precedence order used to locate language profiles dynamically: target-repo `.spit-roast/languages/`, user-local `~/.config/spit-roast/languages/`, installed `spit-roast-lang-*` packs, and bundled Tier 1 profiles under `plugins/spit-roast/references/languages/`.
- **Discovery profile** is the evidence-backed set of language candidates, source roots, generated/vendor exclusions, and confidence notes produced before any source mutation.
- **Language confirmation** is the user checkpoint that accepts or overrides the discovery profile. It is required before docstrings are written.
- **Language extension** is the opt-in flow that bootstraps a schema-valid Tier 2 profile locally or scaffolds a shareable `spit-roast-lang-<lang>` pack when a repository uses an unprofiled language.
- **Adding docstrings** means adding or improving language-idiomatic documentation while preserving valuable handwritten explanations and keeping the diff reviewable.
- **Building docs** means presenting source documentation as an approachable site with landing, user, reference, and maintenance paths.
- **Building man pages** means authoring, linting, and packaging Unix manual pages (`mdoc(7)` or an established repository format) using host-gated `mandoc` or `man-db` tooling discovered read-only before loading platform resources.
- **Blueprint** is the optional read-only component map written to `docs/blueprints/README.md`.
- **Terminal demo** is a deterministic, fixture-backed terminal recording. The preferred durable asset is a self-hosted `.cast` file with a PNG poster or still.
- **Pages publication** is the build-and-deploy path for a GitHub Pages artifact.
- **Site verification** is an optional browser pass over a built or published site. It can report that a browser was unavailable without blocking the core workflow.

The distributable boundary is `plugins/spit-roast/`. Repository governance, evaluation notes, plans, tests, and release policy stay outside that package.
