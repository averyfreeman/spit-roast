# spit-roast

This context records the project vocabulary. Keep definitions precise and free of implementation details.

## Language

- **Spit-roasting** is the end-to-end workflow: inspect a repository, add source docstrings, build a readable documentation site, and prepare safe publication evidence.
- **Discovery profile** is the evidence-backed set of language candidates, source roots, generated/vendor exclusions, and confidence notes produced before any source mutation.
- **Language confirmation** is the user checkpoint that accepts or overrides the discovery profile. It is required before docstrings are written.
- **Adding docstrings** means adding or improving language-idiomatic documentation while preserving valuable handwritten explanations and keeping the diff reviewable.
- **Building docs** means presenting source documentation as an approachable site with landing, user, reference, and maintenance paths.
- **Blueprint** is the optional read-only component map written to `docs/blueprints/README.md`.
- **Terminal demo** is a deterministic, fixture-backed terminal recording. The preferred durable asset is a self-hosted `.cast` file with a PNG poster or still.
- **Pages publication** is the build-and-deploy path for a GitHub Pages artifact.
- **Site verification** is an optional browser pass over a built or published site. It can report that a browser was unavailable without blocking the core workflow.

The distributable boundary is `plugins/spit-roast/`. Repository governance, evaluation notes, and release policy stay outside that package.
