# Stage: Verify the Site

Run this optional stage after a local preview or GitHub Pages deployment when a host browser or browser automation tool is available. This plugin does not bundle a browser MCP server; use only capabilities the host already provides.

## Check

Capture a small, purposeful set of views at desktop and narrow widths. Verify the landing page, primary navigation, language reference, maintenance path, source links, base path, code blocks, terminal poster or still, `.cast` link, and repository link. Check keyboard focus, heading order, readable contrast, visible link states, alt text, and horizontal overflow. Prefer a few inspectable screenshots over a gallery nobody will maintain.

Never capture secrets, private repository content, authenticated dashboards, or personal browser state. Save screenshots only when the user requests durable artifacts and the destination is clear.

## Boundaries

If no browser is available, say so and list the checks that remain unverified. If a browser assertion or screenshot check fails, report the page, viewport, symptom, and likely cause without modifying unrelated source. Browser verification is advisory for the core workflow and must not discard valid docstring or site-build work unless the user made it a release gate.
