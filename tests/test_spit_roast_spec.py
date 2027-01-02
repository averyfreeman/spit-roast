#!/usr/bin/env python3
"""Specification, boundary, and profile contract tests for spit-roast (stdlib only)."""
from __future__ import annotations

import json
import os
import re
import stat
import subprocess
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
PLUGIN_ROOT = REPO_ROOT / "plugins" / "spit-roast"

FRONTMATTER_RE = re.compile(r"\A---\n(.*?)\n---\n", re.DOTALL)
MD_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")


def parse_simple_yaml(text: str) -> dict[str, object]:
    """Parse flat key/value and single-level list YAML without external deps."""
    result: dict[str, object] = {}
    current_list_key: str | None = None
    for raw_line in text.splitlines():
        line = raw_line.rstrip()
        if not line or line.lstrip().startswith("#"):
            continue
        if line.startswith((" ", "\t")) and line.lstrip().startswith("- "):
            if current_list_key is None:
                raise ValueError(f"List item without parent key: {raw_line!r}")
            item = line.lstrip()[2:].strip().strip('"').strip("'")
            cast_list = result[current_list_key]
            assert isinstance(cast_list, list)
            cast_list.append(item)
            continue
        if ":" not in line:
            raise ValueError(f"Expected key: value line, got: {raw_line!r}")
        key, _, raw_val = line.partition(":")
        key = key.strip()
        val = raw_val.strip()
        if not val:
            result[key] = []
            current_list_key = key
        elif val.startswith("[") and val.endswith("]"):
            inner = val[1:-1].strip()
            items = [part.strip().strip('"').strip("'") for part in inner.split(",") if part.strip()]
            result[key] = items
            current_list_key = None
        else:
            if not (val.startswith(('"', "'")) and val.endswith(('"', "'"))) and ": " in val:
                raise ValueError(f"Unquoted ': ' in YAML scalar value: {raw_line!r}")
            result[key] = val.strip('"').strip("'")
            current_list_key = None
    return result


def extract_frontmatter(path: Path) -> tuple[dict[str, object], str]:
    text = path.read_text(encoding="utf-8")
    match = FRONTMATTER_RE.match(text)
    if not match:
        raise AssertionError(f"Missing YAML frontmatter in {path.relative_to(REPO_ROOT)}")
    return parse_simple_yaml(match.group(1)), text[match.end():]


class TestSpitRoastGovernanceAndBoundaries(unittest.TestCase):
    def test_json_manifests_parse_cleanly(self) -> None:
        json_paths = [
            PLUGIN_ROOT / "plugin.json",
            PLUGIN_ROOT / ".codex-plugin" / "plugin.json",
            PLUGIN_ROOT / "package.json",
            REPO_ROOT / "docs" / "adr" / "index.json",
            REPO_ROOT / ".agents" / "plugins" / "marketplace.json",
        ]
        for path in json_paths:
            with self.subTest(path=str(path.relative_to(REPO_ROOT))):
                data = json.loads(path.read_text(encoding="utf-8"))
                self.assertIsInstance(data, dict)

    def test_plugin_json_omits_unknown_top_level_logo(self) -> None:
        manifest = json.loads((PLUGIN_ROOT / "plugin.json").read_text(encoding="utf-8"))
        self.assertNotIn("logo", manifest, "Top-level logo triggers Hermes validator warning")
        interface = manifest["extensions"]["com.openai"]["interface"]
        self.assertEqual(interface["logo"], "./assets/spit-roast.svg")

    def test_dead_scaffolding_removed(self) -> None:
        removed = [
            REPO_ROOT / ".agents" / "skills",
            REPO_ROOT / "CONTEXT-MAP.md",
            REPO_ROOT / "implementation-plan.md",
        ]
        for path in removed:
            with self.subTest(path=str(path.relative_to(REPO_ROOT))):
                self.assertFalse(path.exists(), f"Dead file/dir should be removed: {path}")

    def test_gitignore_ignores_task_runner_state(self) -> None:
        gitignore = (REPO_ROOT / ".gitignore").read_text(encoding="utf-8").splitlines()
        for entry in (
            ".task-runner/",
            ".worktrees/",
            "site/node_modules/",
            "site/dist/",
            "site/.astro/",
        ):
            self.assertIn(entry, gitignore)

    def test_legal_and_notices_docs_have_no_stale_references(self) -> None:
        privacy = (REPO_ROOT / "docs" / "PRIVACY.md").read_text(encoding="utf-8")
        terms = (REPO_ROOT / "docs" / "TERMS.md").read_text(encoding="utf-8")
        notices = (REPO_ROOT / "THIRD_PARTY_NOTICES.md").read_text(encoding="utf-8")
        self.assertNotIn("Spit-roasted source code", privacy)
        self.assertNotIn("homepage metadata", privacy.lower())
        self.assertNotIn("Spit-roasted source code", terms)
        self.assertNotIn(".agents/mattpocock/DEPENDENCY.yaml", notices)

    def test_adr_0006_and_contract_in_sync(self) -> None:
        adr_dir = REPO_ROOT / "docs" / "adr"
        adr_files = sorted(p.name for p in adr_dir.glob("*.md"))
        self.assertIn(
            "0006-dynamic-language-profiles-stage-gating-and-tier2-extensions.md",
            adr_files,
        )
        self.assertIn(
            "0007-add-build-man-skill-with-ecosystem-gated-resources.md",
            adr_files,
        )
        index = json.loads((adr_dir / "index.json").read_text(encoding="utf-8"))
        self.assertEqual(index["decision_count"], len(adr_files))
        indexed_names = [item["filename"] for item in index["decisions"]]
        self.assertEqual(indexed_names, adr_files)

        contract = parse_simple_yaml(
            (REPO_ROOT / "architecture-contract.yaml").read_text(encoding="utf-8")
        )
        contract_adrs = [Path(p).name for p in contract["adr_files"]]  # type: ignore[index]
        self.assertEqual(contract_adrs, adr_files)
        self.assertEqual(contract.get("language_discovery"), "dynamic")
        languages = contract["languages"]
        assert isinstance(languages, list)
        for expected in ("rust", "go", "typescript", "javascript", "python", "bash"):
            self.assertIn(expected, languages)

    def test_package_respects_adr_0001_and_0002_boundaries(self) -> None:
        forbidden_names = {
            "mcp.json",
            "mcp_config.json",
            "hooks.json",
            "market-analysis.md",
            "repository-lessons-analysis.md",
        }
        for path in PLUGIN_ROOT.rglob("*"):
            if path.is_dir():
                continue
            self.assertNotIn(path.name, forbidden_names, f"Forbidden file in package: {path}")
            self.assertNotEqual(path.suffix, ".py", f"No Python runtime allowed in package: {path}")

    def test_skill_frontmatter_valid(self) -> None:
        skill_files = sorted((PLUGIN_ROOT / "skills").glob("*/SKILL.md"))
        self.assertTrue(skill_files, "Expected at least one SKILL.md")
        for skill_md in skill_files:
            with self.subTest(skill=str(skill_md.relative_to(REPO_ROOT))):
                meta, _ = extract_frontmatter(skill_md)
                self.assertEqual(meta.get("name"), skill_md.parent.name)
                desc = meta.get("description", "")
                self.assertIsInstance(desc, str)
                self.assertGreater(len(str(desc).strip()), 10)

    def test_no_stray_executable_bits_on_non_scripts(self) -> None:
        ignored_dirs = {".git", ".task-runner", "__pycache__", "node_modules", ".astro"}
        ignored_site_dirs = {
            REPO_ROOT / "site" / "node_modules",
            REPO_ROOT / "site" / "dist",
            REPO_ROOT / "site" / ".astro",
        }
        offenders: list[str] = []
        for path in REPO_ROOT.rglob("*"):
            if any(part in ignored_dirs for part in path.parts):
                continue
            if any(path == d or d in path.parents for d in ignored_site_dirs):
                continue
            if not path.is_file():
                continue
            if path.suffix in {".sh", ".py"}:
                continue
            mode = path.stat().st_mode
            if mode & (stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH):
                offenders.append(str(path.relative_to(REPO_ROOT)))
        self.assertEqual(offenders, [], f"Non-script files should not be executable: {offenders}")

    def test_docs_site_blueprint_and_generator_present(self) -> None:
        self.assertTrue((REPO_ROOT / "docs" / "blueprints" / "README.md").is_file())
        self.assertTrue((REPO_ROOT / "scripts" / "gen_docs_reference.py").is_file())
        self.assertTrue((REPO_ROOT / "site" / "astro.config.mjs").is_file())
        self.assertTrue((REPO_ROOT / "site" / "package.json").is_file())
        self.assertTrue((REPO_ROOT / "site" / "pnpm-lock.yaml").is_file())
        self.assertTrue((REPO_ROOT / "site" / "src" / "content.config.ts").is_file())
        self.assertTrue((REPO_ROOT / "site" / "src" / "assets" / "hero.png").is_file())
        self.assertTrue((REPO_ROOT / ".github" / "workflows" / "pages.yml").is_file())
        for ref_page in ("skills.md", "stages.md", "languages.md", "tier2-packs.md"):
            self.assertTrue(
                (REPO_ROOT / "site" / "src" / "content" / "docs" / "reference" / ref_page).is_file(),
                f"Missing generated reference page: {ref_page}",
            )

    def test_relative_markdown_links_resolve(self) -> None:
        md_roots = [
            REPO_ROOT / "README.md",
            REPO_ROOT / "AGENTS.md",
            REPO_ROOT / "CONTEXT.md",
            REPO_ROOT / "THIRD_PARTY_NOTICES.md",
            *sorted((REPO_ROOT / "docs").rglob("*.md")),
            *sorted((REPO_ROOT / "specs").rglob("*.md")),
            *sorted(PLUGIN_ROOT.rglob("*.md")),
        ]
        broken: list[str] = []
        for md_file in md_roots:
            if not md_file.exists():
                continue
            text = md_file.read_text(encoding="utf-8")
            # Strip fenced code blocks before checking links.
            cleaned = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
            for match in MD_LINK_RE.finditer(cleaned):
                target = match.group(1).strip()
                if not target or target.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                target_path = target.split("#", 1)[0]
                if not target_path or "<" in target_path or ">" in target_path:
                    continue
                resolved = (md_file.parent / target_path).resolve()
                if not resolved.exists():
                    broken.append(f"{md_file.relative_to(REPO_ROOT)} -> {target}")
        self.assertEqual(broken, [], f"Broken relative markdown links: {broken}")


REQUIRED_PROFILE_FRONTMATTER_KEYS = (
    "id",
    "display_name",
    "languages",
    "tier",
    "manifests",
    "extensions",
    "shebangs",
    "doc_formats",
    "default_doc_format",
    "doc_generators",
)

REQUIRED_PROFILE_HEADINGS = (
    "## Discovery signals",
    "## Default exclusions",
    "## Public surface",
    "## Confirmation questions",
    "## Docstring idioms",
    "## Validation and docs bridge",
)


class TestLanguageProfiles(unittest.TestCase):
    def test_schema_and_template_exist(self) -> None:
        schema = PLUGIN_ROOT / "references" / "language-profile-schema.md"
        template = PLUGIN_ROOT / "references" / "language-profile.template.md"
        self.assertTrue(schema.is_file(), "Missing language-profile-schema.md")
        self.assertTrue(template.is_file(), "Missing language-profile.template.md")

        schema_text = schema.read_text(encoding="utf-8")
        for token in (
            ".spit-roast/languages/",
            "~/.config/spit-roast/languages/",
            "spit-roast-lang-",
            "spit-roast-pack.json",
        ):
            self.assertIn(token, schema_text)

        meta, body = extract_frontmatter(template)
        for key in REQUIRED_PROFILE_FRONTMATTER_KEYS:
            self.assertIn(key, meta, f"Template missing frontmatter key: {key}")
        for heading in REQUIRED_PROFILE_HEADINGS:
            self.assertIn(heading, body, f"Template missing section: {heading}")

    def test_all_dynamic_profiles_conform_to_schema(self) -> None:
        lang_dir = PLUGIN_ROOT / "references" / "languages"
        self.assertTrue(lang_dir.is_dir(), "Missing references/languages/ directory")
        profiles = sorted(lang_dir.glob("*.md"))
        self.assertGreaterEqual(len(profiles), 2, "Expected at least Rust and Go profiles")

        seen_ids: set[str] = set()
        for profile in profiles:
            with self.subTest(profile=profile.name):
                meta, body = extract_frontmatter(profile)
                for key in REQUIRED_PROFILE_FRONTMATTER_KEYS:
                    self.assertIn(key, meta, f"{profile.name} missing key: {key}")
                self.assertEqual(meta["id"], profile.stem)
                seen_ids.add(str(meta["id"]))
                self.assertIsInstance(meta["languages"], list)
                self.assertTrue(meta["languages"], f"{profile.name} languages list must be non-empty")
                self.assertIsInstance(meta["doc_formats"], list)
                self.assertTrue(meta["doc_formats"], f"{profile.name} doc_formats must be non-empty")
                for heading in REQUIRED_PROFILE_HEADINGS:
                    self.assertIn(heading, body, f"{profile.name} missing section: {heading}")

        self.assertIn("rust", seen_ids)
        self.assertIn("go", seen_ids)

    def test_typescript_javascript_profile_contract(self) -> None:
        profile = PLUGIN_ROOT / "references" / "languages" / "typescript-javascript.md"
        self.assertTrue(profile.is_file(), "Missing typescript-javascript.md")
        meta, body = extract_frontmatter(profile)
        self.assertIn("typescript", meta["languages"])  # type: ignore[operator]
        self.assertIn("javascript", meta["languages"])  # type: ignore[operator]
        self.assertIn("TSDoc", meta["doc_formats"])  # type: ignore[operator]
        self.assertIn("JSDoc", meta["doc_formats"])  # type: ignore[operator]
        self.assertIn("typedoc", meta["doc_generators"])  # type: ignore[operator]
        lower = body.lower()
        self.assertIn("starlight", lower)
        self.assertIn("package.json", lower)
        self.assertIn("@param", body)
        self.assertIn("@returns", body)

    def test_python_profile_contract(self) -> None:
        profile = PLUGIN_ROOT / "references" / "languages" / "python.md"
        self.assertTrue(profile.is_file(), "Missing python.md")
        meta, body = extract_frontmatter(profile)
        self.assertIn("python", meta["languages"])  # type: ignore[operator]
        self.assertIn("PEP 257", body)
        for style in ("Google", "NumPy", "Sphinx"):
            self.assertIn(style, body)
        for excl in (".venv/", "__pycache__/"):
            self.assertIn(excl, body)

    def test_bash_profile_contract(self) -> None:
        profile = PLUGIN_ROOT / "references" / "languages" / "bash.md"
        self.assertTrue(profile.is_file(), "Missing bash.md")
        meta, body = extract_frontmatter(profile)
        self.assertIn("bash", meta["languages"])  # type: ignore[operator]
        self.assertIn("bash", meta["shebangs"])  # type: ignore[operator]
        self.assertIn("shdoc", meta["doc_formats"])  # type: ignore[operator]
        lower = body.lower()
        self.assertIn("shebang", lower)
        self.assertIn("shellcheck", lower)
        self.assertIn("bash -n", lower)
        self.assertIn("@description", body)


class TestGatedWorkflowStages(unittest.TestCase):
    EXPECTED_STAGES = (
        "discover.md",
        "confirm-language.md",
        "extend-language.md",
        "blueprint.md",
        "publish-pages.md",
        "verify-site.md",
    )

    LEGACY_REMOVED_SKILLS = (
        "discover-codebase",
        "confirm-language",
        "blueprint",
        "publish-pages",
        "verify-site",
    )

    def test_gated_stage_runbooks_exist(self) -> None:
        stages_dir = PLUGIN_ROOT / "references" / "stages"
        self.assertTrue(stages_dir.is_dir(), "Missing references/stages/ directory")
        actual = sorted(p.name for p in stages_dir.glob("*.md"))
        self.assertEqual(actual, sorted(self.EXPECTED_STAGES))

    def test_legacy_stage_skills_removed_from_top_level_skills(self) -> None:
        skills_dir = PLUGIN_ROOT / "skills"
        for legacy in self.LEGACY_REMOVED_SKILLS:
            with self.subTest(legacy=legacy):
                self.assertFalse(
                    (skills_dir / legacy).exists(),
                    f"Legacy internal stage skill should be gated under references/stages/: {legacy}",
                )

    def test_discover_and_confirm_use_dynamic_resolution_without_rust_go_lockin(self) -> None:
        discover = (PLUGIN_ROOT / "references" / "stages" / "discover.md").read_text(encoding="utf-8")
        confirm = (PLUGIN_ROOT / "references" / "stages" / "confirm-language.md").read_text(encoding="utf-8")
        extend = (PLUGIN_ROOT / "references" / "stages" / "extend-language.md").read_text(encoding="utf-8")

        self.assertIn("../language-profile-schema.md", discover)
        self.assertIn(".spit-roast/languages/", discover)
        self.assertIn("~/.config/spit-roast/languages/", discover)
        self.assertNotIn("Give Rust and Go first-class profiles in v1", discover)

        self.assertIn("../language-profile-schema.md", confirm)
        self.assertNotIn("## Rust profile", confirm)
        self.assertNotIn("## Go profile", confirm)

        self.assertIn("../language-profile.template.md", extend)
        self.assertIn("spit-roast-pack.json", extend)


class TestUserFacingSkills(unittest.TestCase):
    EXPECTED_SKILLS = ("add-docstrings", "build-docs", "build-man", "record-demos", "spit-roast")

    def test_exact_user_facing_skill_set(self) -> None:
        skills_dir = PLUGIN_ROOT / "skills"
        actual = sorted(p.parent.name for p in skills_dir.glob("*/SKILL.md"))
        self.assertEqual(actual, sorted(self.EXPECTED_SKILLS))
        self.assertFalse((skills_dir / "get-started").exists(), "get-started should be renamed to spit-roast")

    def test_user_facing_skills_route_dynamically_without_rust_go_lockin(self) -> None:
        spit_roast = (PLUGIN_ROOT / "skills" / "spit-roast" / "SKILL.md").read_text(encoding="utf-8")
        add_docstrings = (PLUGIN_ROOT / "skills" / "add-docstrings" / "SKILL.md").read_text(encoding="utf-8")
        build_docs = (PLUGIN_ROOT / "skills" / "build-docs" / "SKILL.md").read_text(encoding="utf-8")

        for ref in (
            "../../references/stages/discover.md",
            "../../references/stages/confirm-language.md",
            "../../references/stages/extend-language.md",
            "../../references/stages/blueprint.md",
            "../../references/stages/publish-pages.md",
            "../../references/stages/verify-site.md",
            "../build-man/SKILL.md",
        ):
            self.assertIn(ref, spit_roast)

        self.assertNotIn("Rust and Go", add_docstrings)
        self.assertIn("../../references/stages/discover.md", add_docstrings)
        self.assertIn("../../references/stages/confirm-language.md", add_docstrings)
        self.assertIn("../../references/language-profile-schema.md", add_docstrings)

        self.assertIn("doc_generators", build_docs)
        self.assertIn("../../references/language-profile-schema.md", build_docs)
        self.assertIn("../../references/stages/publish-pages.md", build_docs)
        self.assertIn("../../references/stages/verify-site.md", build_docs)
        self.assertIn("../build-man/SKILL.md", build_docs)


class TestBuildManSkillAndGatedResources(unittest.TestCase):
    EXPECTED_RESOURCES = ("install-toolchain.md", "man-db.md", "mandoc.md")

    def test_build_man_skill_gates_ecosystem_resources_behind_discovery(self) -> None:
        skill_dir = PLUGIN_ROOT / "skills" / "build-man"
        skill_md = skill_dir / "SKILL.md"
        self.assertTrue(skill_md.is_file(), "Missing skills/build-man/SKILL.md")
        meta, body = extract_frontmatter(skill_md)
        self.assertEqual(meta.get("name"), "build-man")
        self.assertIn("man", str(meta.get("description", "")).lower())

        for token in (
            "resources/mandoc.md",
            "resources/man-db.md",
            "resources/install-toolchain.md",
            "mdoc(7)",
            "mandoc",
            "man-db",
        ):
            self.assertIn(token, body)

        resources_dir = skill_dir / "resources"
        self.assertTrue(resources_dir.is_dir(), "Missing skills/build-man/resources/")
        actual = sorted(p.name for p in resources_dir.glob("*.md"))
        self.assertEqual(actual, sorted(self.EXPECTED_RESOURCES))

    def test_mandoc_resource_contract(self) -> None:
        text = (PLUGIN_ROOT / "skills" / "build-man" / "resources" / "mandoc.md").read_text(encoding="utf-8")
        for token in ("mandoc -Tlint", "col -b", "man ./", "man-db"):
            self.assertIn(token, text)

    def test_man_db_resource_contract(self) -> None:
        text = (PLUGIN_ROOT / "skills" / "build-man" / "resources" / "man-db.md").read_text(encoding="utf-8")
        for token in ("groff -ww -z", "man -l", "lexgrog", "mandoc"):
            self.assertIn(token, text)

    def test_install_toolchain_contingency_resource_contract(self) -> None:
        text = (
            PLUGIN_ROOT / "skills" / "build-man" / "resources" / "install-toolchain.md"
        ).read_text(encoding="utf-8")
        for token in (
            "apt",
            "dnf",
            "pacman",
            "apk",
            "zypper",
            "brew",
            "jgm/pandoc",
            "pipe remote downloads directly into a shell",
        ):
            self.assertIn(token, text)
        self.assertIn("confirmation", text.lower())


class TestRecordDemosCommandLayoutAndOnboarding(unittest.TestCase):
    def test_terminal_app_command_demos_resource_contract(self) -> None:
        resource = (
            PLUGIN_ROOT
            / "skills"
            / "record-demos"
            / "resources"
            / "terminal-app-command-demos.md"
        )
        self.assertTrue(resource.is_file(), "Missing terminal-app-command-demos.md")
        text = resource.read_text(encoding="utf-8")
        for token in (
            "terminal / CLI application",
            "Left column",
            "Right column",
            "fit: 'width'",
            "CommandDemo",
            "--cols 72 --rows 14",
            "900px",
        ):
            self.assertIn(token, text)

        record_demos = (PLUGIN_ROOT / "skills" / "record-demos" / "SKILL.md").read_text(encoding="utf-8")
        build_docs = (PLUGIN_ROOT / "skills" / "build-docs" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("resources/terminal-app-command-demos.md", record_demos)
        self.assertIn("../record-demos/resources/terminal-app-command-demos.md", build_docs)

    def test_dependencies_matrix_and_repo_root_install_script(self) -> None:
        deps_doc = PLUGIN_ROOT / "references" / "dependencies.md"
        self.assertTrue(deps_doc.is_file(), "Missing references/dependencies.md")
        deps_text = deps_doc.read_text(encoding="utf-8")
        for token in ("asciinema", "agg", "pnpm", "mandoc", "scripts/install-deps.sh"):
            self.assertIn(token, deps_text)

        installer = REPO_ROOT / "scripts" / "install-deps.sh"
        self.assertTrue(installer.is_file(), "Missing scripts/install-deps.sh")
        syntax = subprocess.run(["sh", "-n", str(installer)], capture_output=True, text=True)
        self.assertEqual(syntax.returncode, 0, syntax.stderr)
        check = subprocess.run(
            ["sh", str(installer), "--check", "--dry-run"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(check.returncode, 0, check.stderr)
        self.assertIn("spit-roast dependency check", check.stdout)


class TestReleaseV070Consistency(unittest.TestCase):
    EXPECTED_VERSION = "0.7.1"

    def test_version_parity_across_manifests_docs_and_pi_shim(self) -> None:
        for manifest_path in (
            PLUGIN_ROOT / "plugin.json",
            PLUGIN_ROOT / ".codex-plugin" / "plugin.json",
            PLUGIN_ROOT / "package.json",
        ):
            data = json.loads(manifest_path.read_text(encoding="utf-8"))
            self.assertEqual(
                data["version"],
                self.EXPECTED_VERSION,
                f"Version mismatch in {manifest_path.relative_to(REPO_ROOT)}",
            )

        pi_shim = (PLUGIN_ROOT / "extensions" / "spit-roast-pi.ts").read_text(encoding="utf-8")
        self.assertIn(f"v{self.EXPECTED_VERSION}", pi_shim)
        self.assertIn("5 skills", pi_shim)
        self.assertIn("build-man", pi_shim)
        self.assertNotIn("get-started", pi_shim)

        for doc_path in (
            REPO_ROOT / "README.md",
            PLUGIN_ROOT / "README.md",
            REPO_ROOT / "docs" / "evaluation-matrix.md",
        ):
            text = doc_path.read_text(encoding="utf-8")
            self.assertIn(
                self.EXPECTED_VERSION,
                text,
                f"Expected version {self.EXPECTED_VERSION} in {doc_path.relative_to(REPO_ROOT)}",
            )

    def test_polyglot_keywords_in_manifests(self) -> None:
        for manifest_path in (
            PLUGIN_ROOT / "plugin.json",
            PLUGIN_ROOT / ".codex-plugin" / "plugin.json",
            PLUGIN_ROOT / "package.json",
        ):
            keywords = json.loads(manifest_path.read_text(encoding="utf-8"))["keywords"]
            for kw in ("typescript", "tsdoc", "python", "bash", "rust", "go", "manpages", "mandoc", "man-db", "mdoc"):
                self.assertIn(
                    kw,
                    keywords,
                    f"Missing keyword {kw!r} in {manifest_path.relative_to(REPO_ROOT)}",
                )

    def test_readmes_and_evaluation_matrix_cleaned_and_expanded(self) -> None:
        root_readme = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
        self.assertNotIn("two earlier analysis reports", root_readme.lower())
        self.assertNotIn("CONTEXT-MAP.md", root_readme)
        self.assertNotIn("Rust or Go profile", root_readme)
        self.assertIn("build-man", root_readme)

        eval_matrix = (REPO_ROOT / "docs" / "evaluation-matrix.md").read_text(encoding="utf-8")
        self.assertNotIn("homepage field", eval_matrix.lower())
        self.assertNotIn("website link on github", eval_matrix.lower())
        for token in ("TypeScript", "TSDoc", "Python", "Bash", "Starlight", "Tier 2", "build-man"):
            self.assertIn(token, eval_matrix)

    def test_formal_spec_and_standardized_agents_directives_present(self) -> None:
        for spec_name in (
            "001-polyglot-dynamic-profiles-v040",
            "003-build-man-skill",
            "004-command-demos-and-dep-onboarding",
        ):
            spec_dir = REPO_ROOT / "specs" / spec_name
            spec_md = spec_dir / "spec.md"
            tasks_md = spec_dir / "tasks.md"
            self.assertTrue(spec_md.is_file(), f"Missing specs/{spec_name}/spec.md")
            self.assertTrue(tasks_md.is_file(), f"Missing specs/{spec_name}/tasks.md")

        spec_text = (REPO_ROOT / "specs" / "001-polyglot-dynamic-profiles-v040" / "spec.md").read_text(encoding="utf-8")
        for token in ("FR-1", "FR-2", "Acceptance Criteria", "references/stages/blueprint.md"):
            self.assertIn(token, spec_text)

        agents_text = (REPO_ROOT / "AGENTS.md").read_text(encoding="utf-8")
        for heading in (
            "## Core Architecture & Vocabulary",
            "## Toolchain & Verification Gates",
            "## Mandatory Task, Worktree, Merge & Semver Release Workflow",
        ):
            self.assertIn(heading, agents_text)
        self.assertIn("git worktree add .worktrees/feat-<slug>", agents_text)
        self.assertIn("0006-dynamic-language-profiles-stage-gating-and-tier2-extensions.md", agents_text)
        self.assertIn("0007-add-build-man-skill-with-ecosystem-gated-resources.md", agents_text)


if __name__ == "__main__":
    unittest.main()
