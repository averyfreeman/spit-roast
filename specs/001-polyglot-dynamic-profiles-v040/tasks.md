# Spit-Roast v0.4.0 Multi-Language & Dynamic Profile Architecture Tasks

> **For agentic workers:** Use `task-runner:run-tasks` to implement this plan task-by-task.

**Goal:** Redesign `spit-roast` into a dynamically extensible polyglot documentation plugin (`v0.4.0`) with 4 streamlined user-facing skills, gated internal workflow stages, 5 built-in Tier 1 language profiles (Rust, Go, TypeScript/JavaScript, Python, Bash), Tier 2 extension pack support, and zero repository technical debt.
**Spec:** [specs/001-polyglot-dynamic-profiles-v040/spec.md](./spec.md) (GitHub Issues `#1`–`#8`)

---

### Task 1: Tech-debt cleanup, file mode normalization, ADR 0006, and spec test harness

**Blocked by:** None (can start immediately)
**GitHub Issue:** #1

- [x] **Step 1: Write the failing test** (`tests/test_spit_roast_spec.py`)
- [x] **Step 2: Run test to verify it fails for the expected reason**
- [x] **Step 3: Implement cleanup, `0644` normalization, ADR 0006, `index.json`, `architecture-contract.yaml`, and `plugin.json` fix**
- [x] **Step 4: Run verification (`unittest`, `hermes`, `agy`)**
- [x] **Step 5: Record evidence via `task_queue.py done 1`**

---

### Task 2: Define language profile schema, template, and dynamic Rust & Go profiles

**Blocked by:** Task 1
**GitHub Issue:** #2

- [x] **Step 1: Write the failing schema & dynamic profile tests**
- [x] **Step 2: Run test to verify it fails**
- [x] **Step 3: Create `language-profile-schema.md`, `language-profile.template.md`, `rust.md`, and `go.md`**
- [x] **Step 4: Run `unittest` to verify green**
- [x] **Step 5: Record evidence via `task_queue.py done 2`**

---

### Task 3: Add TypeScript & JavaScript (TSDoc / JSDoc) dynamic language profile

**Blocked by:** Task 2
**GitHub Issue:** #3

- [x] **Step 1: Write the failing TS/JS profile contract test**
- [x] **Step 2: Run test to verify it fails**
- [x] **Step 3: Create `plugins/spit-roast/references/languages/typescript-javascript.md`**
- [x] **Step 4: Run `unittest` to verify green**
- [x] **Step 5: Record evidence via `task_queue.py done 3`**

---

### Task 4: Add Python (PEP 257 / Google / NumPy / Sphinx-reST) dynamic language profile

**Blocked by:** Task 2
**GitHub Issue:** #4

- [x] **Step 1: Write the failing Python profile contract test**
- [x] **Step 2: Run test to verify it fails**
- [x] **Step 3: Create `plugins/spit-roast/references/languages/python.md`**
- [x] **Step 4: Run `unittest` to verify green**
- [x] **Step 5: Record evidence via `task_queue.py done 4`**

---

### Task 5: Add Bash / POSIX Shell (`shdoc` + structured comments) dynamic language profile

**Blocked by:** Task 2
**GitHub Issue:** #5

- [x] **Step 1: Write the failing Bash profile contract test**
- [x] **Step 2: Run test to verify it fails**
- [x] **Step 3: Create `plugins/spit-roast/references/languages/bash.md`**
- [x] **Step 4: Run `unittest` to verify green**
- [x] **Step 5: Record evidence via `task_queue.py done 5`**

---

### Task 6: Gate internal workflow stages under `references/stages/` (including `extend-language.md`)

**Blocked by:** Task 3, Task 4, Task 5
**GitHub Issue:** #6

- [x] **Step 1: Write the failing gated-stage and legacy-removal tests**
- [x] **Step 2: Run test to verify it fails**
- [x] **Step 3: Create 6 stage runbooks under `references/stages/` and remove 5 legacy stage skill dirs**
- [x] **Step 4: Run `unittest` to verify green**
- [x] **Step 5: Record evidence via `task_queue.py done 6`**

---

### Task 7: Consolidate user-facing skills (`spit-roast`, `add-docstrings`, `build-docs`, `record-demos`)

**Blocked by:** Task 6
**GitHub Issue:** #7

- [x] **Step 1: Write the failing user-facing skill set & dynamic routing tests**
- [x] **Step 2: Run test to verify it fails**
- [x] **Step 3: Rename `get-started` -> `spit-roast` and update `add-docstrings`, `build-docs`, `record-demos`**
- [x] **Step 4: Run `unittest` & `agy plugin validate` to verify green**
- [x] **Step 5: Record evidence via `task_queue.py done 7`**

---

### Task 8: Update manifests, Pi shim, READMEs, evaluation matrix, and bump to `v0.4.0`

**Blocked by:** Task 7
**GitHub Issue:** #8

- [x] **Step 1: Write the failing `v0.4.0` parity, keywords, and docs tests**
- [x] **Step 2: Run test to verify it fails**
- [x] **Step 3: Update manifests, Pi shim, READMEs, and `docs/evaluation-matrix.md`**
- [x] **Step 4: Run full verification (`unittest`, `hermes`, `agy`, `governor`)**
- [x] **Step 5: Record evidence via `task_queue.py done 8`**
