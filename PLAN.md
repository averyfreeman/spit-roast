# Spit-Roast v0.4.0 Multi-Language & Dynamic Profile Architecture Implementation Plan

> **For agentic workers:** Use `task-runner:run-tasks` to implement this plan task-by-task.

**Goal:** Redesign `spit-roast` into a dynamically extensible polyglot documentation plugin (`v0.4.0`) with 4 streamlined user-facing skills, gated internal workflow stages, 5 built-in Tier 1 language profiles (Rust, Go, TypeScript/JavaScript, Python, Bash), Tier 2 extension pack support, and zero repository technical debt.
**Spec:** [specs/001-polyglot-dynamic-profiles-v040/spec.md](specs/001-polyglot-dynamic-profiles-v040/spec.md) and [ADR 0006](docs/adr/0006-dynamic-language-profiles-stage-gating-and-tier2-extensions.md)

## Global Constraints
- Respect ADR 0001: keep repository governance, ADRs, `PLAN.md`, and `tests/` outside `plugins/spit-roast/`.
- Respect ADR 0002: keep `plugins/spit-roast/` skills-first with zero MCP server, app reference, lifecycle hook, or Python runtime inside the distributable package.
- Respect ADR 0003 & ADR 0005: read-only discovery, explicit language-profile confirmation before source writes, minimal context requirements.
- Dynamic language profiles: never hardcode a static subset of languages inside `SKILL.md` or `references/stages/*.md`; enumerate `references/languages/*.md` and the 4-layer Profile Resolution Chain dynamically.
- All non-script tracked files must have mode `0644` (no stray `+x` bits).
- Use stdlib-only Python `unittest` for `tests/test_spit_roast_spec.py`.

## Review Focus
- `hermes plugins validate plugins/spit-roast` exits 0 with zero warnings (no unknown top-level `logo` field).
- `agy plugin validate plugins/spit-roast` exits 0 and reports exactly 4 user-facing skills (`spit-roast`, `add-docstrings`, `build-docs`, `record-demos`).
- Docs-site `package.json` (Astro/Starlight/VitePress/Docusaurus) is explicitly disambiguated from TypeScript/JavaScript source codebases.
- Relative markdown links across `README.md`, `docs/`, and `plugins/spit-roast/` all resolve to real files.

---

### Task 1: Tech-debt cleanup, file mode normalization, ADR 0006, and spec test harness

**Blocked by:** None (can start immediately)
**GitHub Issue:** #1

**Files:**
- Delete: `.agents/skills/go/SKILL.md`, `.agents/skills/rust/SKILL.md`, `CONTEXT-MAP.md`, `implementation-plan.md`
- Create: `docs/adr/0006-dynamic-language-profiles-stage-gating-and-tier2-extensions.md`, `tests/test_spit_roast_spec.py`
- Modify: `plugins/spit-roast/plugin.json`, `docs/PRIVACY.md`, `docs/TERMS.md`, `THIRD_PARTY_NOTICES.md`, `.gitignore`, `AGENTS.md`, `CONTEXT.md`, `architecture-contract.yaml`, `docs/adr/index.json`
- Test: `tests/test_spit_roast_spec.py`

**Interfaces:**
- Consumes: Existing manifests, ADR files `0001`–`0005`, `architecture-contract.yaml`
- Produces: `tests/test_spit_roast_spec.py` unittest harness, ADR 0006, synced `docs/adr/index.json` & `architecture-contract.yaml`, normalized `0644` file modes

- [ ] **Step 1: Write the failing test** (`tests/test_spit_roast_spec.py` asserting clean manifests, zero unknown `logo` key, ADR 0006 sync, no dead Matt files, clean `0644` modes, valid links, ADR 0001/0002 package boundaries)
- [ ] **Step 2: Run test to verify it fails for the expected reason** (`python3 -m unittest discover -s tests -v`)
- [ ] **Step 3: Implement minimal changes** (cleanup dead files, normalize modes, fix `plugin.json` & legal/notice docs, write ADR 0006, sync `index.json` & `architecture-contract.yaml`)
- [ ] **Step 4: Run test to verify it passes** (`python3 -m unittest discover -s tests -v && hermes plugins validate plugins/spit-roast && agy plugin validate plugins/spit-roast`)
- [ ] **Step 5: Record evidence via `task_queue.py done 1`**

---

### Task 2: Define language profile schema, template, and dynamic Rust & Go profiles

**Blocked by:** Task 1
**GitHub Issue:** #2

**Files:**
- Create: `plugins/spit-roast/references/language-profile-schema.md`, `plugins/spit-roast/references/language-profile.template.md`, `plugins/spit-roast/references/languages/rust.md`, `plugins/spit-roast/references/languages/go.md`
- Modify: `tests/test_spit_roast_spec.py`
- Test: `tests/test_spit_roast_spec.py`

**Interfaces:**
- Consumes: `tests/test_spit_roast_spec.py` from Task 1, existing Rust/Go rules from `confirm-language` and `add-docstrings`
- Produces: Canonical YAML frontmatter + 6-section profile schema, 4-layer Profile Resolution Chain, `spit-roast-pack.json` Tier 2 pack spec, template, and `rust.md` / `go.md` profiles

- [ ] **Step 1: Write the failing test** (dynamic profile discovery & schema validator in `tests/test_spit_roast_spec.py` checking schema doc, template, and `rust.md`/`go.md` frontmatter + 6 required sections)
- [ ] **Step 2: Run test to verify it fails for the expected reason** (`python3 -m unittest discover -s tests -v`)
- [ ] **Step 3: Create schema, template, `rust.md`, and `go.md`**
- [ ] **Step 4: Run test to verify it passes** (`python3 -m unittest discover -s tests -v`)
- [ ] **Step 5: Record evidence via `task_queue.py done 2`**

---

### Task 3: Add TypeScript & JavaScript (TSDoc / JSDoc) dynamic language profile

**Blocked by:** Task 2
**GitHub Issue:** #3

**Files:**
- Create: `plugins/spit-roast/references/languages/typescript-javascript.md`
- Modify: `tests/test_spit_roast_spec.py`
- Test: `tests/test_spit_roast_spec.py`

**Interfaces:**
- Consumes: `plugins/spit-roast/references/language-profile-schema.md` from Task 2
- Produces: First-class `typescript-javascript.md` profile with TSDoc/JSDoc rules, Astro/Starlight `docs/package.json` disambiguation, and `tsc`/`eslint-plugin-tsdoc`/`typedoc`/`starlight-typedoc` bridge

- [ ] **Step 1: Write the failing test** (assert `typescript-javascript` profile exists, covers `typescript` + `javascript`, documents TSDoc, JSDoc, and docs-site `package.json` disambiguation)
- [ ] **Step 2: Run test to verify it fails for the expected reason** (`python3 -m unittest discover -s tests -v`)
- [ ] **Step 3: Create `plugins/spit-roast/references/languages/typescript-javascript.md`**
- [ ] **Step 4: Run test to verify it passes** (`python3 -m unittest discover -s tests -v`)
- [ ] **Step 5: Record evidence via `task_queue.py done 3`**

---

### Task 4: Add Python (PEP 257 / Google / NumPy / Sphinx-reST) dynamic language profile

**Blocked by:** Task 2
**GitHub Issue:** #4

**Files:**
- Create: `plugins/spit-roast/references/languages/python.md`
- Modify: `tests/test_spit_roast_spec.py`
- Test: `tests/test_spit_roast_spec.py`

**Interfaces:**
- Consumes: `plugins/spit-roast/references/language-profile-schema.md` from Task 2
- Produces: First-class `python.md` profile with PEP 257 + Google/NumPy/Sphinx-reST dialect preservation, `.venv`/`__pycache__` exclusions, and `py_compile`/`ruff`/`mypy`/`pytest`/`mkdocstrings`/`sphinx`/`pdoc` bridge

- [ ] **Step 1: Write the failing test** (assert `python` profile exists, covers PEP 257, Google/NumPy/Sphinx styles, and `.venv`/`__pycache__` exclusions)
- [ ] **Step 2: Run test to verify it fails for the expected reason** (`python3 -m unittest discover -s tests -v`)
- [ ] **Step 3: Create `plugins/spit-roast/references/languages/python.md`**
- [ ] **Step 4: Run test to verify it passes** (`python3 -m unittest discover -s tests -v`)
- [ ] **Step 5: Record evidence via `task_queue.py done 4`**

---

### Task 5: Add Bash / POSIX Shell (`shdoc` + structured comments) dynamic language profile

**Blocked by:** Task 2
**GitHub Issue:** #5

**Files:**
- Create: `plugins/spit-roast/references/languages/bash.md`
- Modify: `tests/test_spit_roast_spec.py`
- Test: `tests/test_spit_roast_spec.py`

**Interfaces:**
- Consumes: `plugins/spit-roast/references/language-profile-schema.md` from Task 2
- Produces: First-class `bash.md` profile with read-only shebang detection, `shdoc` vs structured `#` comments confirmation, shebang/`shellcheck` preservation, and `bash -n`/`shellcheck`/`shfmt`/`bats`/`shdoc` bridge

- [ ] **Step 1: Write the failing test** (assert `bash` profile exists, covers shebangs, `shdoc`, `shellcheck`, and read-only inspection)
- [ ] **Step 2: Run test to verify it fails for the expected reason** (`python3 -m unittest discover -s tests -v`)
- [ ] **Step 3: Create `plugins/spit-roast/references/languages/bash.md`**
- [ ] **Step 4: Run test to verify it passes** (`python3 -m unittest discover -s tests -v`)
- [ ] **Step 5: Record evidence via `task_queue.py done 5`**

---

### Task 6: Gate internal workflow stages under `references/stages/` (including `extend-language.md`)

**Blocked by:** Task 3, Task 4, Task 5
**GitHub Issue:** #6

**Files:**
- Create: `plugins/spit-roast/references/stages/discover.md`, `plugins/spit-roast/references/stages/confirm-language.md`, `plugins/spit-roast/references/stages/extend-language.md`, `plugins/spit-roast/references/stages/blueprint.md`, `plugins/spit-roast/references/stages/publish-pages.md`, `plugins/spit-roast/references/stages/verify-site.md`
- Delete: `plugins/spit-roast/skills/discover-codebase/SKILL.md`, `plugins/spit-roast/skills/confirm-language/SKILL.md`, `plugins/spit-roast/skills/blueprint/SKILL.md`, `plugins/spit-roast/skills/publish-pages/SKILL.md`, `plugins/spit-roast/skills/verify-site/SKILL.md`
- Modify: `tests/test_spit_roast_spec.py`
- Test: `tests/test_spit_roast_spec.py`

**Interfaces:**
- Consumes: `references/language-profile-schema.md`, `references/language-profile.template.md`, `references/languages/*.md`
- Produces: 6 gated internal stage runbooks using dynamic 4-layer profile resolution and on-the-fly Tier 2 `extend-language.md` bootstrapping

- [ ] **Step 1: Write the failing test** (assert all 6 stage files exist under `references/stages/`, legacy standalone stage skill dirs are removed, `discover.md`/`confirm-language.md` reference the dynamic profile resolution chain without hardcoded Rust/Go-only wording, and `extend-language.md` links to schema & template)
- [ ] **Step 2: Run test to verify it fails for the expected reason** (`python3 -m unittest discover -s tests -v`)
- [ ] **Step 3: Create the 6 stage reference files and remove the 5 legacy stage skill folders**
- [ ] **Step 4: Run test to verify it passes** (`python3 -m unittest discover -s tests -v`)
- [ ] **Step 5: Record evidence via `task_queue.py done 6`**

---

### Task 7: Consolidate user-facing skills (`spit-roast`, `add-docstrings`, `build-docs`, `record-demos`)

**Blocked by:** Task 6
**GitHub Issue:** #7

**Files:**
- Create: `plugins/spit-roast/skills/spit-roast/SKILL.md`
- Delete: `plugins/spit-roast/skills/get-started/SKILL.md`
- Modify: `plugins/spit-roast/skills/add-docstrings/SKILL.md`, `plugins/spit-roast/skills/build-docs/SKILL.md`, `plugins/spit-roast/skills/record-demos/SKILL.md`, `tests/test_spit_roast_spec.py`
- Test: `tests/test_spit_roast_spec.py`

**Interfaces:**
- Consumes: `plugins/spit-roast/references/stages/*.md` and `plugins/spit-roast/references/languages/*.md` from Tasks 2–6
- Produces: Exactly 4 streamlined, language-agnostic user-facing skills under `plugins/spit-roast/skills/`

- [ ] **Step 1: Write the failing test** (assert `plugins/spit-roast/skills/` contains exactly `spit-roast`, `add-docstrings`, `build-docs`, `record-demos`, none hardcode a Rust/Go-only subset, all frontmatter & relative links are valid)
- [ ] **Step 2: Run test to verify it fails for the expected reason** (`python3 -m unittest discover -s tests -v`)
- [ ] **Step 3: Rename `get-started` -> `spit-roast` and update `add-docstrings`, `build-docs`, `record-demos`**
- [ ] **Step 4: Run test to verify it passes** (`python3 -m unittest discover -s tests -v && agy plugin validate plugins/spit-roast`)
- [ ] **Step 5: Record evidence via `task_queue.py done 7`**

---

### Task 8: Update manifests, Pi shim, READMEs, evaluation matrix, and bump to `v0.4.0`

**Blocked by:** Task 7
**GitHub Issue:** #8

**Files:**
- Modify: `plugins/spit-roast/plugin.json`, `plugins/spit-roast/.codex-plugin/plugin.json`, `plugins/spit-roast/package.json`, `plugins/spit-roast/extensions/spit-roast-pi.ts`, `plugins/spit-roast/README.md`, `README.md`, `docs/evaluation-matrix.md`, `tests/test_spit_roast_spec.py`
- Test: `tests/test_spit_roast_spec.py`

**Interfaces:**
- Consumes: Finalized 4-skill layout, 6 stage references, 5 Tier 1 profiles, and Tier 2 pack spec from Tasks 1–7
- Produces: Coherent `v0.4.0` release candidate passing unit tests, Hermes validator (zero warnings), and Antigravity CLI validator

- [ ] **Step 1: Write the failing test** (assert `0.4.0` version parity across all manifests, READMEs, `spit-roast-pi.ts`, and `docs/evaluation-matrix.md`; assert polyglot keywords; assert no stale `set-homepage` or cryptic analysis-report prose in `README.md` or `evaluation-matrix.md`)
- [ ] **Step 2: Run test to verify it fails for the expected reason** (`python3 -m unittest discover -s tests -v`)
- [ ] **Step 3: Update manifests, Pi shim, READMEs, and evaluation matrix**
- [ ] **Step 4: Run full verification suite** (`python3 -m unittest discover -s tests -v && hermes plugins validate plugins/spit-roast && agy plugin validate plugins/spit-roast`)
- [ ] **Step 5: Record evidence via `task_queue.py done 8`**
