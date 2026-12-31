# Stage: Publish Pages

Run this stage only after `build-docs` has established a site root and produced a passing local build. GitHub Pages publication is an external release operation, not a side effect of generating Markdown.

## Prepare

Inspect the repository's existing Pages settings, workflows, default branch, site base path, package manager, lockfile, output directory, and GitHub authentication state. Reuse a sound workflow when possible. If a workflow is missing, propose a least-privilege GitHub Actions workflow that checks out the repository, installs locked dependencies, builds the site, uploads the Pages artifact, and deploys via the repository's Pages configuration.

Keep permissions narrow, configure concurrency to avoid overlapping deployments, and never print tokens or private URLs into logs. Validate the built artifact locally before proposing publication.

## Separate operations

Treat these as distinct steps with separate status and approvals:

- site generation and local build;
- workflow creation or update;
- Pages artifact publication;
- deployment completion and URL verification.

Do not assume or report a repository homepage/website metadata update merely because a Pages deployment succeeded; repository metadata updates are outside `spit-roast`.

## Failure handling

If GitHub authentication, permissions, Pages environment settings, dependency installation, or remote build fails, preserve the local site and report the exact failure boundary. Never delete useful local diffs or retry external publication indefinitely. Report the artifact path, build result, workflow result, deployment URL or run ID when available, and the next recoverable action.
