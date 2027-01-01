---
name: build-docs
description: Create or improve an Astro/Starlight-style documentation site with a custom landing page, practical navigation, dynamically integrated language references, and an optional GitHub Pages path.
---

# Build docs

Use this skill when the user asks for a documentation site or wants source documentation presented as a polished, navigable project home. Keep site generation separate from docstring edits and separate again from Pages deployment.

## Inspect first

1. Check for an existing static-site or documentation setup (Astro/Starlight, Markdown docs, or native API doc configs). Preserve a healthy established site rather than replacing it blindly.
2. Load active language profile(s) from the Profile Resolution Chain in [language-profile-schema.md](../../references/language-profile-schema.md) and read each profile's `doc_generators` frontmatter and `## Validation and docs bridge` section to discover the repository's native reference-generation tools.
3. Identify the package manager, lockfile, site root, output directory, base path, source-of-truth content, and any existing deployment workflow before proposing changes.

If no site exists, propose a site root and wait for explicit approval before creating it.

## Site shape

- Lead with a clear custom landing page that explains the project quickly.
- Organize navigation into user/getting-started guides, generated language reference(s), examples/demos, and maintenance/contribution notes.
- **Terminal / CLI applications:** Do not isolate demos on a separate page; merge them into a unified Command Reference page (compact resizable demo player on the left, written command + sub-argument definitions on the right) using [terminal-app-command-demos.md](../record-demos/resources/terminal-app-command-demos.md).
- Distinguish generated API reference pages from hand-authored guides and link back to source definitions. Avoid hand-duplicating full API signatures when a profile's `doc_generators` tool can generate or link them.
- Ensure narrow-screen readability, keyboard navigation, logical heading order, visible focus states, descriptive link text, alt text for posters/stills, stable code blocks, and a clear link back to the repository.

## Build contract

- Use the repository's existing package manager and lockfile; never quietly introduce a second package manager.
- Configure the site base path from the target Pages URL instead of hardcoding a guessed repository name.
- Build locally and validate links and generated output before proposing publication; keep generated output out of source control unless the repository's workflow requires it.
- When the user asks to author Unix man pages, add terminal demos, publish to GitHub Pages, or verify the site in a browser, hand off cleanly to [build-man](../build-man/SKILL.md), [record-demos](../record-demos/SKILL.md), [publish-pages.md](../../references/stages/publish-pages.md), or [verify-site.md](../../references/stages/verify-site.md) with separate approvals.

Report the site root, source content, integrated `doc_generators`, output artifact, base-path assumption, build command, validation result, and any unavailable accessibility or browser checks.
