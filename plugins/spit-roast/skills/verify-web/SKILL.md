---
name: verify-web
description: Optionally verify a generated or published documentation site in an available browser, including responsive layout, navigation, accessibility, and media links.
---

# Verify the site in a browser

Use this skill after a local preview or Pages deployment when a host browser or browser automation tool is available. This plugin does not bundle a browser MCP server; use only the capabilities the host already provides.

## Check

Capture a small, purposeful set of views at desktop and narrow widths. Verify the landing page, primary navigation, language reference, maintenance path, source links, base path, code blocks, terminal poster or still, `.cast` link, and repository link. Check keyboard focus, heading order, readable contrast, visible link states, alt text, and obvious overflow. Prefer a few inspectable screenshots over a gallery nobody will maintain.

Do not capture secrets, private repository content, authenticated dashboards, or personal browser state. Store screenshots only when the user asks for durable artifacts and the destination is clear.

## Boundaries

If no browser is available, say so and report the checks that remain unverified. If a screenshot or browser assertion fails, report the page, viewport, symptom, and likely cause without changing unrelated source. Browser verification is advisory for the core workflow: it must not block docstring generation or a valid Pages artifact unless the user made it a release gate.

