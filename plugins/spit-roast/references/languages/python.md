---
id: python
display_name: Python
languages: [python]
tier: 1
manifests: [pyproject.toml, setup.py, setup.cfg, uv.lock, poetry.lock, Pipfile, requirements.txt]
extensions: [.py, .pyi]
shebangs: [python, python3]
doc_formats: [Google, NumPy, Sphinx-reST]
default_doc_format: Google (PEP 257)
doc_generators: [mkdocstrings, sphinx, pdoc, pydoc]
---

# Python Profile

## Discovery signals

- Primary manifests: `pyproject.toml`, `setup.py`, `setup.cfg`, `uv.lock`, `poetry.lock`, `Pipfile`, `requirements*.txt`.
- Source roots: `src/<pkg>/`, top-level package directories containing `__init__.py`, standalone CLI scripts with `#!/usr/bin/env python3` shebangs, and `.pyi` stub packages.
- Existing doc markers: PEP 257 `"""..."""` docstrings, `ruff` pydocstyle rules (`D*` in `pyproject.toml`), `mkdocs.yml` (`mkdocstrings`), `docs/conf.py` (Sphinx), or `pdoc` configuration.

## Default exclusions

- `.venv/`, `venv/`, `.env/`, `__pycache__/`, `.pytest_cache/`, `.mypy_cache/`, `.ruff_cache/`, `.tox/`, `.nox/`, `*.egg-info/`, `dist/`, `build/`, `site/`, and `.git/`.
- Generated source: protobuf stubs (`*_pb2.py`, `*_pb2.pyi`), database migrations (`migrations/`), and tool-generated clients.
- Exclude `tests/`, `test_*.py`, `*_test.py`, `conftest.py`, and `scripts/` unless explicitly opted in.

## Public surface

- Module docstrings (`__init__.py` and public modules), symbols listed in `__all__`, public classes, dataclasses, protocols, functions, methods, and custom exception classes.
- Treat leading-underscore names (`_helper`, `_internal`) as private unless the user explicitly includes internal APIs; document dunder methods only when they define non-obvious public behavior.

## Confirmation questions

- Which packages or source roots are in scope?
- Confirm docstring style: preserve the repository's existing style (**Google**, **NumPy**, or **Sphinx/reST**), or default to **Google** style (PEP 257) when no style is established.
- When PEP 484 type annotations are present in signatures, should parameter/return types be omitted from docstring prose (recommended) or repeated?
- Should private helpers, CLI entrypoints, or doctest examples be included?

## Docstring idioms

- Follow PEP 257: use triple double quotes (`"""..."""`) as the first statement of modules, classes, and functions, opening with a single-line imperative summary sentence.
- Match the confirmed dialect (**Google**: `Args:`, `Returns:`, `Raises:`, `Yields:`, `Examples:`; **NumPy**: underlined `Parameters`, `Returns`, `Raises`; **Sphinx/reST**: `:param name:`, `:returns:`, `:raises Exc:`).
- Do not duplicate PEP 484 signature type annotations in prose unless the repository's linter or style guide requires it.
- Preserve `# type: ignore`, `# noqa`, `# pragma: no cover`, and existing doctests (`>>>`).
- Document raised exceptions, side effects, mutation, and async/context-manager contracts only when evidenced by code or tests.

## Validation and docs bridge

- Repository checks when available: `python3 -m py_compile <files>`, `ruff check` / `ruff format --check`, `mypy` or `pyright`, `pytest` (including `--doctest-modules` if used), and `python3 -m pydoc <module>`.
- Docs bridge: integrate with `mkdocs` (`mkdocstrings`), `sphinx-build` (`autodoc` / `napoleon`), or `pdoc` when configured, or link generated Markdown/HTML API reference into an Astro/Starlight site.
