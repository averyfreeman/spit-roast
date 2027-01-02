# Spit-Roasted Project Documentation (`spit-roast`)

![Spit-Roasted Project Documentation hero](assets/hero.png)

Polyglot documentation plugin (`v0.7.1`) for **Hermes Agent**, **Pi Coder (`pi`)**, **OpenAI Codex CLI (`codex`)**, and **Antigravity CLI (`agy`) / Antigravity IDE**.

Spit-Roast discovers language profiles from your repository and adds idiomatic source docstrings after you confirm the scope. It also builds an Astro Starlight site, authors portable Unix man pages (`mandoc` and `man-db` compatible), records reproducible terminal demos, and prepares a reviewable GitHub Pages path.

Read the full documentation at **[averyfreeman.github.io/spit-roast](https://averyfreeman.github.io/spit-roast/)**.

## Supported coding harnesses

| Priority | Harness | Installation |
| :--- | :--- | :--- |
| **1** | **Hermes Agent** | Symlink `~/.hermes/plugins/spit-roast -> $HOME/.agents/plugins/spit-roast/plugins/spit-roast` and run `hermes plugins enable spit-roast` |
| **2** | **Pi Coder (`pi`)** | Run `pi install $HOME/.agents/plugins/spit-roast/plugins/spit-roast` to load all 5 user-facing skills and the `/spit-roast-info` command shim |
| **3** | **Codex CLI (`codex`)** | Register with [plugin-governor](https://github.com/averyfreeman/plugin-governor) or run `codex plugin marketplace add` |
| **4** | **Antigravity CLI (`agy`) & IDE** | Symlink `~/.gemini/config/plugins/spit-roast -> $HOME/.agents/plugins/spit-roast/plugins/spit-roast` and run `agy plugin enable spit-roast` |

The distributable package under `plugins/spit-roast/` stays portable and skills-first. It ships zero MCP servers, app references, lifecycle hooks, or Python runtimes.

## Why Spit-Roast?

Codebases rot when docstrings lag behind exports and READMEs drift out of sync with real source files. AI agents can help, yet asking one to document a repo often causes guessed languages, unreviewed rewrites, or edits inside `vendor/` and `node_modules/`. Spit-Roast prevents those mistakes with four clear rules:

1. Read-only discovery runs first. The agent inspects manifests, extensions, and first-line shebangs without running project scripts. It reports candidates, source roots, confidence, and exclusions before it proposes edits.
2. Confirmation blocks every write. You approve the language profile, comment dialect, write roots, and exclusions before `add-docstrings` edits a single file. Meaningful handwritten comments stay intact.
3. Internal stages and platform resources load on demand. Only 5 user-facing skills appear in agent menus (`spit-roast`, `add-docstrings`, `build-docs`, `build-man`, and `record-demos`). Six internal runbooks stay in `plugins/spit-roast/references/stages/` and `build-man`'s `mandoc` / `man-db` / install runbooks stay gated under `skills/build-man/resources/`.
4. Language profiles resolve dynamically. Core skills never hardcode a fixed language list. You can override or add languages per repository, per workstation, or through shareable `spit-roast-lang-*` packs.

## User-facing skills and gated stages

Spit-Roast exposes 5 skills in your agent menu:

- `spit-roast` runs the full workflow from discovery through GitHub Pages publication, or runs one requested stage and stops.
- `add-docstrings` adds idiomatic docstrings to public symbols after profile and scope confirmation.
- `build-docs` builds an Astro Starlight site that integrates each language profile's native `doc_generators`.
- `build-man` authors and validates portable Unix man pages (`mdoc(7)` by default) with read-only host discovery gating `resources/mandoc.md`, `resources/man-db.md`, and `resources/install-toolchain.md`.
- `record-demos` captures deterministic asciinema `.cast` terminal demos with PNG posters, plus a gated merged Command Reference layout (left resizable demo, right written command + sub-args) for terminal applications.

Six gated stage runbooks live under `plugins/spit-roast/references/stages/`: `discover`, `confirm-language`, `extend-language`, `blueprint`, `publish-pages`, and `verify-site`.

## Dynamic language profiles and Tier 2 packs

Bundled Tier 1 profiles live under `plugins/spit-roast/references/languages/`:

- Rust (`rust.md`): `///` and `//!` Rustdoc comments with `cargo doc`.
- Go (`go.md`): Go doc package and exported symbol comments with `pkgsite`.
- TypeScript / JavaScript (`typescript-javascript.md`): TSDoc and JSDoc with Astro/Starlight docs-site disambiguation.
- Python (`python.md`): PEP 257 docstrings preserving Google, NumPy, or Sphinx-reST dialect.
- Bash / POSIX Shell (`bash.md`): `shdoc` or structured `#` comments with read-only shebang inspection.

You can extend Spit-Roast for Tier 2 languages such as Zig, Elixir, Swift, Java/Kotlin, C#, C/C++, or Ruby without changing core skills. Profiles resolve in four layers, and the highest layer wins on a matching `id`:

1. `<target-repo>/.spit-roast/languages/*.md` for repository-local overrides
2. `~/.config/spit-roast/languages/*.md` for user-local extensions
3. Installed `spit-roast-lang-*/languages/*.md` packs using the `spit-roast-pack.json` contract in [`language-profile-schema.md`](plugins/spit-roast/references/language-profile-schema.md)
4. `plugins/spit-roast/references/languages/*.md` for bundled Tier 1 profiles

## Ecosystem companions

Spit-Roast works standalone or alongside three companion plugins:

- [plugin-governor](https://github.com/averyfreeman/plugin-governor) keeps one canonical Git checkout of every plugin and links it across Hermes, Pi, Codex, and Antigravity.
- [spec-bbq](https://github.com/averyfreeman/spec-bbq) handles specification-driven planning, domain modeling, and architecture review, and hands off to `spit-roast` for blueprints and documentation passes.
- [task-runner](https://github.com/averyfreeman/task-runner) turns specifications into dependency-ordered task queues with verification evidence per commit.

## Repository layout

- `plugins/spit-roast/` holds the distributable plugin package (`skills/`, `references/stages/`, `references/languages/`, `extensions/`, and manifests).
- `site/` holds the Astro Starlight documentation site published to [averyfreeman.github.io/spit-roast](https://averyfreeman.github.io/spit-roast/).
- `scripts/gen_docs_reference.py` generates Starlight Markdown reference pages from live skill, stage, and language profile files using only the Python standard library.
- `scripts/install-deps.sh` audits and installs optional companion tools (`node`/`pnpm`, `asciinema`/`agg`, `mandoc`/`groff`, `gh`) by capability tier (`./scripts/install-deps.sh --check` or `--tier docs,demos,man,gh`).
- `docs/adr/` and `docs/blueprints/README.md` store architecture decision records (`index.json`) and the repository component blueprint.
- `CONTEXT.md` and `architecture-contract.yaml` define project vocabulary and architecture rules.
- `tests/test_spit_roast_spec.py` runs the stdlib Python specification and boundary test suite.
- `.agents/plugins/marketplace.json` provides the repo-local marketplace entry for local testing.

## Development checks

```bash
python3 -m unittest discover -s tests -v
python3 scripts/gen_docs_reference.py
hermes plugins validate plugins/spit-roast
agy plugin validate plugins/spit-roast
pnpm --dir site build
```

## License and attribution

Released under the [MIT License](LICENSE) (Copyright (c) 2026 Avery Freeman). See [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) for historical attributions.
