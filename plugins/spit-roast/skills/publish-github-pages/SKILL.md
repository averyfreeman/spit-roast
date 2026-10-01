---
name: publish-github-pages
description: Build, validate, and prepare or publish a documentation site through GitHub Pages with an explicit artifact and deployment status.
---

# Publish through GitHub Pages

Use this skill after the site has a known source root and a successful local build. Pages publication is an external release operation, not a side effect of generating Markdown.

## Prepare

Inspect the repository's existing Pages settings, workflows, default branch, site base path, package manager, lockfile, output directory, and authentication state. Reuse a sound workflow when possible. If a workflow is missing, propose a least-privilege GitHub Actions path that checks out the repository, installs the locked dependencies, builds the site, uploads the artifact, and deploys it through the repository's Pages configuration.

Keep permissions narrow, use concurrency to avoid overlapping deployments, and do not print tokens or private URLs into logs. Validate the site and artifact before asking to publish. A build that only works on the local machine is not ready for Pages.

## Separate operations

Treat these as distinct steps with distinct status:

- site generation and local build;
- workflow creation or update;
- Pages artifact publication;
- deployment completion and URL verification;
- repository homepage metadata update.

Do not report a repository website link change merely because a Pages deployment succeeded. Hand the homepage operation to the dedicated skill and request its own confirmation.

## Failure handling

If GitHub authentication, permissions, the Pages environment, dependency installation, or the remote build fails, preserve the local site and explain the exact boundary. Do not delete a useful diff or retry external publication indefinitely. Report the artifact path, build result, workflow result, deployment URL or run identifier when available, and the next recoverable action.

