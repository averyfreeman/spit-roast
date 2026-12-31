# Stage: Extend with a Tier 2 Language Profile

Use this opt-in stage when [discover.md](./discover.md) detects a language that has no installed profile across the Profile Resolution Chain, or when the user explicitly asks to add or customize support for a Tier 2 language (such as Zig, Elixir, Swift, Java/Kotlin, C#, C/C++, or Ruby).

## 1. Inspect evidence and draft a compliant profile

1. Read [language-profile-schema.md](../language-profile-schema.md) and [language-profile.template.md](../language-profile.template.md).
2. Inspect the target repository read-only for manifests, file extensions, shebangs, existing doc comments, linters/formatters, and doc generators.
3. Draft a complete `<id>.md` profile with:
   - valid YAML frontmatter (`id`, `display_name`, `languages`, `tier: 2`, `manifests`, `extensions`, `shebangs`, `doc_formats`, `default_doc_format`, `doc_generators`);
   - all six required sections (`## Discovery signals`, `## Default exclusions`, `## Public surface`, `## Confirmation questions`, `## Docstring idioms`, `## Validation and docs bridge`).
4. Mark any unverified toolchain details clearly instead of guessing.

## 2. Ask the user where to install the profile

Present the drafted profile for review and ask the user to choose one destination (or decline):

1. **Repository-local override:** `<target-repo>/.spit-roast/languages/<id>.md` — scopes the profile to this repository so teammates can commit and share it.
2. **User-local global extension:** `~/.config/spit-roast/languages/<id>.md` — immediately extends local `spit-roast` across all repositories on this machine without modifying the core plugin.
3. **Standalone Tier 2 Language Pack repo:** Scaffold `spit-roast-lang-<name>/` containing `spit-roast-pack.json`, `languages/<id>.md`, and `README.md` (following the pack contract in [language-profile-schema.md](../language-profile-schema.md)), ready to manage under `~/.agents/plugins/spit-roast-lang-<name>/` or share on GitHub.

## 3. Write only after explicit approval, then resume

- Never write a profile file or create a pack directory without explicit user approval of the target path and contents.
- Never push, initialize remotes, or modify unrelated repositories automatically.
- Once saved, verify the file conforms to [language-profile-schema.md](../language-profile-schema.md) and immediately return to [confirm-language.md](./confirm-language.md) using the newly installed profile.
