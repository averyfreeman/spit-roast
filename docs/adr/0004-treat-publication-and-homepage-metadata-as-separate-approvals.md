---
status: accepted
---

# Treat publication and homepage metadata as separate approvals

GitHub Pages deployment publishes a site artifact, while the website shown on a repository explorer page is repository homepage metadata. They have different APIs, risks, and rollback paths. We decided: Build and validate the documentation site before Pages deployment. Treat workflow changes, Pages publication, branch/PR operations, and the repository homepage field as distinct operations. Request explicit confirmation for homepage metadata changes and honor Git BBQ's host approval gates for remote and push actions. The reason is: Separating the operations prevents a successful Pages deployment from being mistaken for a homepage update and keeps external mutations reviewable. A failed browser check or homepage update must not erase a valid docstring or site build.
