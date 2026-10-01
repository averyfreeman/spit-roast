---
name: set-homepage
description: Review and explicitly update a GitHub repository's homepage metadata as a separate operation from GitHub Pages deployment.
---

# Set the repository homepage

Use this skill when the user asks to add the website link shown on a GitHub repository explorer page. Interpret “website” as the repository's homepage metadata field unless the user says otherwise.

## Confirm the target

Read the current repository metadata and show the proposed URL. It may be the deployed Pages URL, a custom domain, or another user-specified project home. Do not infer it from a README badge, a workflow file, or the existence of a Pages artifact. Check that the URL is the intended public destination and that the user understands this changes repository metadata.

Ask for explicit confirmation immediately before the metadata write. Preserve the current value if confirmation is withheld. Verify the exact value after a successful update and report the old and new state without exposing credentials.

Missing GitHub authentication, insufficient permission, an invalid URL, or an API failure blocks this operation only. It must not block local docstrings, site generation, or a previously successful Pages build.

