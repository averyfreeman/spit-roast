# Spit-roasted source code

Spit-roasted source code (or just `@spit-roast`) is a skills-first OpenAI plugin for turning a whole repository into a friendlier meal: clearer language-specific docstrings, a polished documentation site, reproducible terminal demos, and a reviewable GitHub Pages path.

The first release is deliberately portable. It ships related skills and no bundled MCP server, app reference, or lifecycle hook. That keeps the plugin useful in a plain coding-agent session and leaves room for a future hosted surface if real usage earns one.

## The workflow

1. Discover the repository without writing to it.
2. Show language candidates, evidence, confidence, roots, and exclusions.
3. Ask the user to confirm or override the Rust or Go profile before source edits.
4. Season public symbols with idiomatic documentation while preserving meaningful handwritten prose.
5. Splay the result into an Astro/Starlight-style documentation site with a custom landing page and practical navigation.
6. Capture deterministic terminal walkthroughs as small, self-hosted `.cast` files with PNG posters when the repository benefits from a demo.
7. Build and publish the site through GitHub Pages when requested.
8. Treat the repository homepage field as its own explicit operation. A Pages URL and the website link shown on the repository explorer page are related, but they are not the same setting.
9. Optionally verify the live site in a browser. A missing browser should not spoil the docstrings or the deployment.

The skills are cautious about generated code, vendored dependencies, ambiguous languages, secrets, and unreviewed Git mutations. “Whole repository” means the workflow looks broadly before it edits narrowly.

## Repository layout

- `plugins/spit-roast/` is the distributable package.
- `.agents/plugins/marketplace.json` is the repo-local marketplace entry for personal testing.
- `docs/adr/` records durable architecture decisions.
- `.githabits.yaml` records the approval-gated Git policy.
- `CONTEXT.md` and `CONTEXT-MAP.md` hold the repository vocabulary and navigation.

The two earlier analysis reports are intentionally not copied here. Their filenames are ignored defensively in case they wander into the checkout later.

## Development checks

Use the plugin validator against `plugins/spit-roast/`, validate the root and Codex manifests as JSON, run Git BBQ assessment and validation, scan the package for secrets, and inspect the final package for accidental app, MCP, hook, placeholder, or generated-site files before a release tag.

The initial release target is `v0.1.0`. Remote creation and pushes remain approval-gated even though the repository policy enables those actions.

