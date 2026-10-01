---
status: accepted
---

# Use a skills-first plugin boundary for v1

The first release needs a portable end-to-end workflow but does not need a hosted service, bundled app reference, or lifecycle hook. Public plugin submission currently has additional constraints around those extensions. We decided: Ship related skills for discovery, language confirmation, docstring seasoning, documentation splaying, terminal demos, GitHub Pages publishing, homepage metadata, browser verification, and Git BBQ integration. Do not ship an MCP server, app reference, or lifecycle hook in v1. The reason is: Skills keep the workflow composable and portable across hosts. Optional browser tooling remains a verification step rather than a hard dependency, and the package can be evaluated locally before any public submission.
