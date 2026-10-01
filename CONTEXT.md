# codex-spit-roast-plugin

This context records the project vocabulary. Keep definitions precise and free of implementation details.

## Language

- **Spit-roasting** is the end-to-end workflow: inspect a repository, season its source documentation, splay a readable documentation site, and prepare safe publication evidence.
- **Discovery profile** is the evidence-backed set of language candidates, source roots, generated/vendor exclusions, and confidence notes produced before any source mutation.
- **Language confirmation** is the user checkpoint that accepts or overrides the discovery profile. It is required before docstrings are written.
- **Seasoning** means adding or improving language-idiomatic documentation while preserving valuable handwritten explanations and keeping the diff reviewable.
- **Splaying** means presenting source documentation as an approachable site with landing, user, reference, and maintenance paths.
- **Terminal demo** is a deterministic, fixture-backed terminal recording. The preferred durable asset is a self-hosted `.cast` file with a PNG poster or still.
- **Pages publication** is the build-and-deploy path for a GitHub Pages artifact.
- **Homepage metadata** is the repository `homepage` field shown as the website link on a GitHub repository explorer page. It is separate from Pages publication.
- **Web verification** is an optional browser pass over a built or published site. It can report that a browser was unavailable without blocking the core workflow.
- **Git BBQ integration** means respecting repository context, ADRs, and `.githabits.yaml` when present. Git BBQ is helpful context, not a hard plugin dependency.

The distributable boundary is `plugins/spit-roast/`. Repository governance, evaluation notes, and release policy stay outside that package.
