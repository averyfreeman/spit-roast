# Language Profile Schema & Extension Contract

Spit-roast discovers language support dynamically from self-describing Markdown profile files. Skills and stage runbooks read installed profiles on demand instead of hardcoding language lists.

## Four-Layer Profile Resolution Chain

When discovering or loading profiles, scan these locations in precedence order (highest precedence wins when two profiles share the same `id`):

1. **Target repository overrides:** `<target-repo>/.spit-roast/languages/*.md`
2. **User-local extensions:** `~/.config/spit-roast/languages/*.md`
3. **Installed Tier 2 language packs:** `~/.agents/plugins/spit-roast-lang-*/languages/*.md` (and any sibling `spit-roast-lang-*` directory under active harness plugin roots)
4. **Bundled Tier 1 profiles:** `<spit-roast-plugin-root>/references/languages/*.md`

Ignore non-profile files such as `README.md` or templates (`*.template.md`).

## Required Frontmatter

Every profile file `<id>.md` must begin with YAML frontmatter containing:

```yaml
---
id: <kebab-case-id-matching-filename-stem>
display_name: <Human-readable name>
languages: [<canonical-language-ids>]
tier: 1 # 1 for bundled profiles, 2 for extension/community/local profiles
manifests: [<manifest-or-config-filenames>]
extensions: [<dot-prefixed-file-extensions>]
shebangs: [<interpreter-names-or-empty-list>]
doc_formats: [<supported-docstring-dialects>]
default_doc_format: <default-dialect-when-repo-has-none>
doc_generators: [<native-or-ecosystem-doc-tools>]
---
```

## Required Body Sections

Every profile must include these six level-2 headings in order:

1. `## Discovery signals` — Manifests, extensions, shebangs, workspace markers, and false-positive disambiguation rules.
2. `## Default exclusions` — Generated, vendored, build, cache, and dependency paths excluded unless explicitly opted in.
3. `## Public surface` — How public/exported symbols, entrypoints, and modules are identified.
4. `## Confirmation questions` — Language-specific dialect, scope, or convention choices to confirm before writing.
5. `## Docstring idioms` — Exact comment syntax, tags, preservation rules, and safety/truthfulness constraints.
6. `## Validation and docs bridge` — Syntax checks, formatters, linters, tests, and documentation generators that integrate with `build-docs`.

Use [language-profile.template.md](./language-profile.template.md) when drafting a new profile.

## Tier 2 Language Pack Contract (`spit-roast-lang-*`)

External or community language packs may ship a single language per repository (for example, `spit-roast-lang-swift` or `spit-roast-lang-zig`) or group a related family (for example, `spit-roast-lang-jvm`).

```text
spit-roast-lang-<name>/
├── spit-roast-pack.json
├── languages/
│   └── <id>.md
└── README.md
```

Minimal `spit-roast-pack.json`:

```json
{
  "schema_version": 1,
  "name": "spit-roast-lang-<name>",
  "version": "0.1.0",
  "description": "Tier 2 language profile pack for spit-roast",
  "profiles": [
    "languages/<id>.md"
  ]
}
```

Packs are pure Markdown + JSON (no runtime code, MCP servers, or hooks required). Users can install a pack by cloning it under `~/.agents/plugins/spit-roast-lang-<name>` or symlinking its `languages/*.md` files into `~/.config/spit-roast/languages/`.
