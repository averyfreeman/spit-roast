---
name: splay-documentation
description: Create or improve an Astro/Starlight-style documentation site with a custom landing page, practical navigation, generated references, and a configurable GitHub Pages base path.
---

# Splay the documentation

Use this skill when the user asks for a documentation site or wants source documentation presented as a polished, navigable project home. Keep site generation separate from docstring edits and separate again from Pages deployment.

## Inspect first

Look for an existing Astro, Starlight, Markdown, RustDoc, Go documentation, or static-site setup. Preserve an established site when it already has a healthy build. Identify the package manager, lockfile, site root, output directory, base path, source-of-truth content, and existing deployment workflow before proposing changes.

If no site exists, propose a site root and wait for approval before creating it. Do not replace an existing documentation system merely because Astro or Starlight is familiar.

## Site shape

Aim for a custom landing page that explains the project quickly, then navigation grouped into user or getting-started material, language reference, examples and demos, and maintenance or contribution notes. Generated reference pages should link back to source and distinguish generated material from hand-authored guidance.

Make the site readable on narrow screens and with keyboard navigation. Provide meaningful headings, visible focus, useful link text, alt text for posters and stills, stable code blocks, and a clear path back to the repository. Keep the prose casual, clear, and lightly warm; do not bury a small project under a documentation cathedral.

## Build contract

Use the repository's package manager and lockfile. Pin or preserve dependency versions rather than quietly introducing a second package manager. Configure the project base path from the eventual Pages URL instead of hardcoding a guessed repository name. Build locally before publication, validate links and generated output, and keep generated output out of source control unless the repository's existing workflow requires it.

Report the site root, source content, output artifact, base-path assumption, build command, validation result, and any accessibility or browser checks that were not available.

