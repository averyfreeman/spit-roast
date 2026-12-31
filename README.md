# Spit-Roasted Project Documentation (`spit-roast`)

![Spit-Roasted Project Documentation hero](assets/hero.png)

Spit-Roasted Project Documentation (`spit-roast`, `v0.4.0`) is a skills-first, polyglot, multi-harness plugin for **Hermes Agent**, **Pi Coder (`pi`)**, **OpenAI Codex CLI (`codex`)**, and **Antigravity CLI (`agy`) / Antigravity IDE**. It dynamically discovers language profiles, adds idiomatic source-level docstrings, builds an Astro/Starlight documentation site, records reproducible terminal demos, and prepares a reviewable GitHub Pages path.

## Supported Harnesses

| Priority | Harness | Installation |
| :--- | :--- | :--- |
| **1** | **Hermes Agent** | Symlink `~/.hermes/plugins/spit-roast -> $HOME/.agents/plugins/spit-roast/plugins/spit-roast` and run `hermes plugins enable spit-roast` |
| **2** | **Pi Coder (`pi`)** | `pi install $HOME/.agents/plugins/spit-roast/plugins/spit-roast` (loads all 4 user-facing skills + `/spit-roast-info` extension shim) |
| **3** | **Codex CLI (`codex`)** | Register via [Governor](https://github.com/averyfreeman/plugin-governor) or `codex plugin marketplace add` |
| **4** | **Antigravity CLI (`agy`) & IDE** | Symlink `~/.gemini/config/plugins/spit-roast -> $HOME/.agents/plugins/spit-roast/plugins/spit-roast` and run `agy plugin enable spit-roast` |

The plugin is deliberately portable and skills-first: it ships no bundled MCP server, app reference, lifecycle hook, or runtime inside `plugins/spit-roast/`.

## Streamlined skills & gated stages

Only **4 user-facing skills** are exposed in harness menus (`spit-roast`, `add-docstrings`, `build-docs`, `record-demos`). Internal workflow checkpoints (`discover`, `confirm-language`, `extend-language`, `blueprint`, `publish-pages`, `verify-site`) live under `plugins/spit-roast/references/stages/` and are loaded progressively on demand.

## Dynamic language profiles & Tier 2 packs

Bundled Tier 1 profiles live under `plugins/spit-roast/references/languages/`:

- **Rust** (`rust.md`) — `///` / `//!` Rustdoc
- **Go** (`go.md`) — Go doc / `pkgsite`
- **TypeScript / JavaScript** (`typescript-javascript.md`) — TSDoc / JSDoc with Astro/Starlight docs-site disambiguation
- **Python** (`python.md`) — PEP 257 with Google / NumPy / Sphinx-reST dialect preservation
- **Bash / POSIX Shell** (`bash.md`) — `shdoc` or structured `#` comments with read-only shebang inspection

Additional Tier 2 languages (Zig, Elixir, Swift, Java/Kotlin, C#, C/C++, Ruby, and more) can extend `spit-roast` without modifying core skills via:

1. `<target-repo>/.spit-roast/languages/*.md` (repo-local overrides)
2. `~/.config/spit-roast/languages/*.md` (user-local extensions)
3. Installed `spit-roast-lang-*/languages/*.md` packs (`spit-roast-pack.json` contract in [`language-profile-schema.md`](plugins/spit-roast/references/language-profile-schema.md))

## Repository layout

- `plugins/spit-roast/` — distributable plugin package (`skills/`, `references/stages/`, `references/languages/`, `extensions/`, manifests).
- `.agents/plugins/marketplace.json` — repo-local marketplace entry for local testing.
- `docs/adr/` — durable architecture decisions and `index.json`.
- `CONTEXT.md` & `architecture-contract.yaml` — repository vocabulary and architecture contract.
- `tests/test_spit_roast_spec.py` — stdlib Python specification and boundary test suite.

## Development checks

```bash
python3 -m unittest discover -s tests -v
hermes plugins validate plugins/spit-roast
agy plugin validate plugins/spit-roast
```

## License & Attribution

Released under the [MIT License](LICENSE) (Copyright (c) 2026 Avery Freeman). See [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) for historical attributions.
