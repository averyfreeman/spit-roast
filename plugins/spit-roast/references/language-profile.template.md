---
id: example-language
display_name: Example Language
languages: [example]
tier: 2
manifests: [example.toml]
extensions: [.ex]
shebangs: []
doc_formats: [ExampleDoc]
default_doc_format: ExampleDoc
doc_generators: [example-doc]
---

# Example Language Profile

Replace this template with evidence-backed rules for the target language. Keep instructions concise and actionable.

## Discovery signals

- Manifests and workspace files that identify the language.
- Source extensions, entrypoints, or read-only shebang patterns.
- Disambiguation rules for files shared with unrelated tooling.

## Default exclusions

- Build output, dependency caches, vendored trees, and generated files to skip by default.

## Public surface

- How exported symbols, modules, types, functions, or CLI entrypoints are defined in this language.

## Confirmation questions

- Dialect or formatting choices to confirm before writing docstrings.
- Optional scope questions (tests, examples, internal helpers).

## Docstring idioms

- Canonical comment syntax and placement rules.
- Tags/sections to use when evidenced, plus rules for preserving handwritten prose and compiler/linter directives.
- Never invent performance, concurrency, error, or compatibility claims unsupported by code or tests.

## Validation and docs bridge

- Built-in or repository-configured syntax, lint, format, and test checks (run only what is installed).
- Documentation generators and how their output links into an Astro/Starlight site.
