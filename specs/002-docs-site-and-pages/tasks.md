# Spit-Roast v0.5.0 Documentation Site, Reference Generator & GitHub Pages Tasks

> **For agentic workers:** Use `task-runner:run-tasks` to implement this plan task-by-task.

**Goal:** Ship a dynamically generated Astro Starlight documentation site under `site/`, least-privilege GitHub Pages deployment, TSDoc + zero-dep reference generator, component blueprint, STE80-humanized README, and `v0.5.0` release for `averyfreeman/spit-roast`.
**Spec:** [specs/002-docs-site-and-pages/spec.md](./spec.md) (GitHub Issues `#9`–`#14`)

---

### Task 1: Tech debt cleanup, `.gitignore`, blueprint, and spec 002

**Blocked by:** None
**GitHub Issue:** #9

**Files:**
- Create: `specs/002-docs-site-and-pages/spec.md`, `specs/002-docs-site-and-pages/tasks.md`, `docs/blueprints/README.md`
- Modify: `.gitignore`, `PLAN.md`

- [ ] **Step 1: Update `.gitignore`** to ignore `site/node_modules/`, `site/dist/`, and `site/.astro/`
- [ ] **Step 2: Align root `PLAN.md`** with `specs/002-docs-site-and-pages/`
- [ ] **Step 3: Write `docs/blueprints/README.md`** following `plugins/spit-roast/references/stages/blueprint.md`
- [ ] **Step 4: Verify ADR 0001/0002 boundaries, `0644` modes, and run `unittest`, `hermes`, `agy`**
- [ ] **Step 5: Record evidence via `task_queue.py done 1` and commit**

---

### Task 2: Add TSDoc to Pi shim and zero-dep docs reference generator

**Blocked by:** Task 1
**GitHub Issue:** #10

**Files:**
- Create: `scripts/gen_docs_reference.py`, `site/src/content/docs/reference/{skills,stages,languages,tier2-packs}.md`
- Modify: `plugins/spit-roast/extensions/spit-roast-pi.ts`

- [ ] **Step 1: Add clean TSDoc (`/** ... */`)** to `plugins/spit-roast/extensions/spit-roast-pi.ts`
- [ ] **Step 2: Create stdlib-only `scripts/gen_docs_reference.py`** dynamically reading skills, stages, language profiles, and Tier 2 pack schema
- [ ] **Step 3: Run `python3 scripts/gen_docs_reference.py`** and verify generated Markdown reference pages
- [ ] **Step 4: Run `python3 -m unittest discover -s tests -v`**
- [ ] **Step 5: Record evidence via `task_queue.py done 2` and commit**

---

### Task 3: Enhance README and ancillary docs with 3-pass STE80 humanization

**Blocked by:** Task 1
**GitHub Issue:** #11

**Files:**
- Modify: `README.md`, `plugins/spit-roast/README.md`, `docs/evaluation-matrix.md`

- [ ] **Step 1: Enhance `README.md`** with an engaging "Why Spit-Roast?" opening modeled on `governor/README.md`, live Starlight site link, and companion plugin links (`spec-bbq`, `task-runner`, `plugin-governor`)
- [ ] **Step 2: Verify `plugins/spit-roast/README.md` and `docs/*.md`** for factual accuracy and alignment
- [ ] **Step 3: Run 3 passes of STE80 humanization** on `README.md` and verify with `ste_check.py`
- [ ] **Step 4: Run `python3 -m unittest discover -s tests -v`**
- [ ] **Step 5: Record evidence via `task_queue.py done 3` and commit**

---

### Task 4: Scaffold Astro Starlight site under `site/` and update spec tests

**Blocked by:** Task 2, Task 3
**GitHub Issue:** #12

**Files:**
- Create: `site/package.json`, `site/tsconfig.json`, `site/src/content.config.ts`, `site/astro.config.mjs`, `site/src/assets/hero.png`, `site/src/content/docs/index.mdx`, `site/src/content/docs/guides/*.md`, `site/src/content/docs/architecture/*.md`, `site/pnpm-lock.yaml`
- Modify: `tests/test_spit_roast_spec.py`

- [ ] **Step 1: Scaffold `site/` configuration and copy `assets/hero.png` to `site/src/assets/hero.png`**
- [ ] **Step 2: Author splash landing page, guides, and architecture pages** and regenerate reference pages
- [ ] **Step 3: Run `pnpm --dir site install` and `pnpm --dir site build`**
- [ ] **Step 4: Update `tests/test_spit_roast_spec.py`** to ignore `site/node_modules`/`site/dist`/`site/.astro` and assert `site/astro.config.mjs` (plus `.github/workflows/pages.yml` and `0.5.0` ready for Task 5)
- [ ] **Step 5: Record evidence via `task_queue.py done 4` and commit**

---

### Task 5: Add GitHub Pages workflow, bump to `v0.5.0`, verify full gate, and release

**Blocked by:** Task 4
**GitHub Issue:** #13

**Files:**
- Create: `.github/workflows/pages.yml`
- Modify: `plugins/spit-roast/plugin.json`, `plugins/spit-roast/.codex-plugin/plugin.json`, `plugins/spit-roast/package.json`, `plugins/spit-roast/extensions/spit-roast-pi.ts`, `plugins/spit-roast/README.md`, `README.md`, `docs/evaluation-matrix.md`, `tests/test_spit_roast_spec.py`

- [ ] **Step 1: Create least-privilege `.github/workflows/pages.yml`**
- [ ] **Step 2: Bump `0.4.0` -> `0.5.0`** across all manifests, Pi shim, READMEs, `docs/evaluation-matrix.md`, and `tests/test_spit_roast_spec.py`
- [ ] **Step 3: Run full verification gate** (`unittest`, `hermes`, `agy`, `pnpm --dir site build`) with zero warnings and zero stray `+x` bits
- [ ] **Step 4: Record evidence via `task_queue.py done 5` and commit**
- [ ] **Step 5: Fast-forward merge into `main`, remove worktree & branch, re-run full gate on `main`, tag `v0.5.0`, and push `origin main --tags`**

---

### Task 6: Enable GitHub Pages, update repo metadata/topics, and close issues

**Blocked by:** Task 5
**GitHub Issue:** #14

- [ ] **Step 1: Enable GitHub Pages (`build_type=workflow`) and trigger/verify `pages.yml` workflow run**
- [ ] **Step 2: Update GitHub repo description, homepage (`https://averyfreeman.github.io/spit-roast/`), and topics**
- [ ] **Step 3: Close GitHub Issues `#9`–`#14`** citing merged commit SHA, `v0.5.0`, and live site URL
- [ ] **Step 4: Verify Pages URL / workflow run status and report final summary**
