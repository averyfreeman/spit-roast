---
status: accepted
---

# Keep the distributable package separate from repository governance

The project needs a public-ready plugin package and a repository that can carry Git BBQ context, ADRs, validation projections, and local evaluation files. Mixing those concerns would make the package harder to review and could accidentally ship private working context. We decided: Keep the distributable plugin at plugins/spit-roast/. Keep Git BBQ governance, ADRs, projections, and release policy at the repository root. Do not copy the earlier market-analysis.md or repository-lessons-analysis.md reports into the package or repository. The reason is: A small package boundary makes marketplace inspection predictable while preserving the working repository's useful engineering history. The two report names are ignored defensively in case they are copied into the checkout later.
