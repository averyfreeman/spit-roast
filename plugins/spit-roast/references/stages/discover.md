# Stage: Discover the Codebase

Run this stage before docstring edits or when the user asks which languages and documentation roots a repository contains. **This stage is strictly read-only.**

## 1. Enumerate available language profiles dynamically

Follow the four-layer Profile Resolution Chain in [language-profile-schema.md](../language-profile-schema.md) (highest precedence wins on duplicate `id`):

1. `<target-repo>/.spit-roast/languages/*.md` (repository-local overrides or custom profiles)
2. `~/.config/spit-roast/languages/*.md` (user-local extensions)
3. `~/.agents/plugins/spit-roast-lang-*/languages/*.md` and sibling `spit-roast-lang-*` packs under active harness plugin roots
4. `../languages/*.md` (bundled Tier 1 profiles)

Read each profile's YAML frontmatter (`id`, `display_name`, `languages`, `manifests`, `extensions`, `shebangs`) to build the active matcher table. Do **not** assume a fixed hardcoded list of languages; whatever profiles exist in the resolution chain are first-class for this session.

## 2. Inspect the target repository

Inspect tracked files, directory layout, `.gitignore`, repository instruction files, and small relevant manifests from the repository root. Match files against the `manifests`, `extensions`, and `shebangs` declared by installed profiles:

- For extensionless files under `bin/`, `scripts/`, or repo root, read only the first line to check for `#!...` shebangs.
- **Never execute project scripts or build tools during discovery.** A build script can have side effects and is not proof of a language by itself.
- Read the `## Discovery signals` and `## Default exclusions` sections of any matched profile to apply language-specific disambiguation rules (such as separating a static docs site's `package.json` from primary source code).

## 3. Classify candidates

For every detected language candidate, report:

- language and matched profile `id` (plus which resolution layer supplied it), or `unprofiled` if no installed profile matches;
- likely source roots and representative paths;
- evidence observed and its strength;
- confidence: `high`, `medium`, or `low`;
- public-symbol conventions and existing documentation style;
- generated, vendored, fixture, example, and test paths;
- paths excluded from later writes and why.

If a repository uses a language with **no installed profile**, report it honestly as an unprofiled candidate and note that the user can opt into [extend-language.md](./extend-language.md) to bootstrap a local or pack-based profile before editing. Never pretend an unprofiled language has a complete profile.

## 4. Exclusions and safety

Assume build, dependency, cache, generated, and tool-owned trees (such as `target/`, `vendor/`, `node_modules/`, `.venv/`, `__pycache__/`, `dist/`, `build/`, `.astro/`, `.next/`, `coverage/`, `*.egg-info/`, and `.git/`) plus any profile-specific `## Default exclusions` are excluded unless the user explicitly names a safe exception.

Watch for obvious credentials and private data without copying secrets into the report. Describe sensitive path categories without printing secret values.

## 5. Output

Return a concise discovery report containing:

1. Candidate table (language, profile `id` & source layer, roots, evidence, confidence).
2. Proposed default profile(s) and documentation roots.
3. Explicit exclusions list.
4. Exact confirmation needed next (proceeding to [confirm-language.md](./confirm-language.md), or [extend-language.md](./extend-language.md) for unprofiled languages).

Do not modify source, documentation, workflows, Git configuration, repository metadata, or the working tree during discovery.
