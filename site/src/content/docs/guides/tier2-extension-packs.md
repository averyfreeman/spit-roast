---
title: Tier 2 Extension Packs
description: Extend Spit-Roast to Zig, Elixir, Swift, Java/Kotlin, C#, C/C++, Ruby, or custom internal languages using pure Markdown profiles and spit-roast-pack.json.
---

When a repository uses a language without a bundled Tier 1 profile, Spit-Roast never guesses or fabricates rules. Discovery reports the language as `unprofiled` and offers the opt-in `extend-language` stage.

## Three ways to install a Tier 2 profile

1. **Repository-local override (`<target-repo>/.spit-roast/languages/<id>.md`)** — Commit the profile with the project so every teammate and coding harness uses the exact same dialect, exclusions, and validation commands.
2. **User-local extension (`~/.config/spit-roast/languages/<id>.md`)** — Extend Spit-Roast globally across all repositories on your workstation without modifying the core plugin.
3. **Standalone Tier 2 pack (`spit-roast-lang-<name>/`)** — Package one language (such as `spit-roast-lang-zig`) or a related family (such as `spit-roast-lang-jvm`) in a shareable Git repository.

## Pack structure

Tier 2 packs are pure Markdown and JSON. They require zero Python scripts, MCP servers, or hooks.

```text
spit-roast-lang-zig/
├── spit-roast-pack.json
├── languages/
│   └── zig.md
└── README.md
```

```json
{
  "schema_version": 1,
  "name": "spit-roast-lang-zig",
  "version": "0.1.0",
  "description": "Tier 2 Zig language profile pack for spit-roast",
  "profiles": [
    "languages/zig.md"
  ]
}
```

## Profile contract checklist

Every profile `<id>.md` must define:

- YAML frontmatter matching `language-profile.template.md` (`id`, `display_name`, `languages`, `tier`, `manifests`, `extensions`, `shebangs`, `doc_formats`, `default_doc_format`, `doc_generators`).
- All six required sections in order: `Discovery signals`, `Default exclusions`, `Public surface`, `Confirmation questions`, `Docstring idioms`, and `Validation and docs bridge`.

See the generated [Tier 2 Packs & Profile Schema reference](../../reference/tier2-packs/) for the exact keys and section contract extracted from the live template.
