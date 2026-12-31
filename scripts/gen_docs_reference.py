#!/usr/bin/env python3
"""Generate Starlight Markdown reference pages from live spit-roast plugin files.

Reads YAML frontmatter and Markdown sections directly from:
- ``plugins/spit-roast/skills/*/SKILL.md`` (and any gated ``skills/*/resources/*.md``)
- ``plugins/spit-roast/references/stages/*.md``
- ``plugins/spit-roast/references/languages/*.md``
- ``plugins/spit-roast/references/language-profile-schema.md``

Writes generated reference pages into ``site/src/content/docs/reference/`` using
only the Python standard library.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
PLUGIN_ROOT = REPO_ROOT / "plugins" / "spit-roast"
REFERENCE_OUT = REPO_ROOT / "site" / "src" / "content" / "docs" / "reference"
GITHUB_BLOB_BASE = "https://github.com/averyfreeman/spit-roast/blob/main"

FRONTMATTER_RE = re.compile(r"\A---\n(.*?)\n---\n", re.DOTALL)
H1_RE = re.compile(r"^#\s+(.+)$", re.MULTILINE)
H2_RE = re.compile(r"^##\s+(.+)$", re.MULTILINE)

STAGE_ORDER = (
    "discover",
    "confirm-language",
    "extend-language",
    "blueprint",
    "publish-pages",
    "verify-site",
)

SKILL_ORDER = (
    "spit-roast",
    "add-docstrings",
    "build-docs",
    "build-man",
    "record-demos",
)


def parse_simple_yaml(text: str) -> dict[str, object]:
    """Parse flat key/value pairs and single-level lists from YAML frontmatter.

    Args:
        text: Raw YAML block extracted between ``---`` delimiters.

    Returns:
        Mapping of frontmatter keys to parsed strings or lists of strings.

    Raises:
        ValueError: If a list item appears without a parent key or a line lacks ``:``.
    """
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
            result[key] = val.strip('"').strip("'")
            current_list_key = None
    return result


def extract_frontmatter(path: Path) -> tuple[dict[str, object], str]:
    """Extract parsed YAML frontmatter and body text from a Markdown file.

    Args:
        path: Path to the Markdown file.

    Returns:
        Tuple of ``(frontmatter_dict, markdown_body)``. When no frontmatter block
        exists, returns an empty dict and the full file text.
    """
    text = path.read_text(encoding="utf-8")
    match = FRONTMATTER_RE.match(text)
    if not match:
        return {}, text
    return parse_simple_yaml(match.group(1)), text[match.end():]


def extract_h1_and_lead(body: str) -> tuple[str, str]:
    """Return the first H1 heading and first non-empty prose paragraph.

    Args:
        body: Markdown content without YAML frontmatter.

    Returns:
        Tuple of ``(title, lead_paragraph)``.
    """
    title_match = H1_RE.search(body)
    title = title_match.group(1).strip() if title_match else ""
    after_h1 = body[title_match.end():] if title_match else body
    paragraphs: list[str] = []
    current: list[str] = []
    for line in after_h1.splitlines():
        stripped = line.strip()
        if not stripped:
            if current:
                paragraphs.append(" ".join(current))
                current = []
            continue
        if stripped.startswith("#"):
            break
        current.append(stripped)
    if current:
        paragraphs.append(" ".join(current))
    lead = paragraphs[0] if paragraphs else ""
    # Strip relative markdown links in lead summaries so generated pages do not emit broken links.
    lead = re.sub(r"\[([^\]]+)\]\(\.\.?/[^)]+\)", r"`\1`", lead)
    return title, lead


def extract_sections(body: str) -> list[tuple[str, str]]:
    """Split a Markdown document into ordered ``(heading, content)`` level-2 sections.

    Args:
        body: Markdown content without YAML frontmatter.

    Returns:
        Ordered list of ``(h2_title, section_body)`` pairs.
    """
    matches = list(H2_RE.finditer(body))
    sections: list[tuple[str, str]] = []
    for idx, match in enumerate(matches):
        heading = match.group(1).strip()
        start = match.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(body)
        sections.append((heading, body[start:end].strip()))
    return sections


def fmt_code_list(values: object) -> str:
    """Format a YAML list or scalar into inline Markdown code spans.

    Args:
        values: List of strings or scalar string value from frontmatter.

    Returns:
        Comma-separated inline code spans, or an em-dash placeholder when empty.
    """
    if isinstance(values, list):
        cleaned = [f"`{item}`" for item in values if str(item).strip()]
        return ", ".join(cleaned) if cleaned else "—"
    text = str(values).strip()
    return f"`{text}`" if text else "—"


def github_source_link(rel_path: str) -> str:
    """Build a GitHub blob Markdown link for a repository-relative path.

    Args:
        rel_path: Path relative to the repository root.

    Returns:
        Markdown link pointing at the file on ``main``.
    """
    return f"[`{rel_path}`]({GITHUB_BLOB_BASE}/{rel_path})"


def generate_skills_page(version: str) -> str:
    """Build the Starlight reference page for user-facing skills.

    Args:
        version: Current plugin version from ``plugins/spit-roast/plugin.json``.

    Returns:
        Complete Markdown content for ``reference/skills.md``.
    """
    skill_paths = sorted((PLUGIN_ROOT / "skills").glob("*/SKILL.md"))
    order_map = {name: idx for idx, name in enumerate(SKILL_ORDER)}
    skill_paths.sort(key=lambda p: (order_map.get(p.parent.name, 99), p.parent.name))

    lines: list[str] = [
        "---",
        "title: User-Facing Skills",
        f"description: Generated reference for the {len(skill_paths)} user-facing skills exposed by spit-roast across Hermes, Pi Coder, Codex, and Antigravity.",
        "sidebar:",
        "  order: 1",
        "---",
        "",
        "<!-- Generated by scripts/gen_docs_reference.py from plugins/spit-roast/skills/*/SKILL.md. Do not hand-edit. -->",
        "",
        f"Spit-Roast `v{version}` exposes **{len(skill_paths)} user-facing skills** across supported harnesses. Internal checkpoints stay gated under `plugins/spit-roast/references/stages/` and host-specific skill guides stay gated under `skills/<skill>/resources/`, loading strictly on demand.",
        "",
        "## Skill Summary",
        "",
        "| Skill | Description | Source |",
        "| :--- | :--- | :--- |",
    ]

    details: list[str] = []
    for path in skill_paths:
        meta, body = extract_frontmatter(path)
        name = str(meta.get("name", path.parent.name))
        desc = str(meta.get("description", "")).replace("|", "\\|")
        rel = str(path.relative_to(REPO_ROOT)).replace("\\", "/")
        lines.append(f"| `{name}` | {desc} | {github_source_link(rel)} |")

        title, lead = extract_h1_and_lead(body)
        sections = extract_sections(body)
        section_names = ", ".join(f"`{heading}`" for heading, _ in sections)
        details.extend(
            [
                f"## `{name}`",
                "",
                f"**Title:** {title or name}  ",
                f"**Source:** {github_source_link(rel)}",
                "",
                desc,
                "",
            ]
        )
        if lead:
            details.extend([lead, ""])
        if section_names:
            details.extend([f"**Runbook sections:** {section_names}", ""])
        resource_paths = sorted((path.parent / "resources").glob("*.md"))
        if resource_paths:
            res_links = ", ".join(
                github_source_link(str(res.relative_to(REPO_ROOT)).replace("\\", "/"))
                for res in resource_paths
            )
            details.extend([f"**Gated resources (loaded on demand):** {res_links}", ""])

    lines.append("")
    lines.extend(details)
    return "\n".join(lines).rstrip() + "\n"


def generate_stages_page() -> str:
    """Build the Starlight reference page for gated internal workflow stages.

    Returns:
        Complete Markdown content for ``reference/stages.md``.
    """
    stage_paths = sorted((PLUGIN_ROOT / "references" / "stages").glob("*.md"))
    order_map = {name: idx for idx, name in enumerate(STAGE_ORDER)}
    stage_paths.sort(key=lambda p: (order_map.get(p.stem, 99), p.stem))

    lines: list[str] = [
        "---",
        "title: Gated Workflow Stages",
        "description: Generated reference for progressive-disclosure stage runbooks under plugins/spit-roast/references/stages/.",
        "sidebar:",
        "  order: 2",
        "---",
        "",
        "<!-- Generated by scripts/gen_docs_reference.py from plugins/spit-roast/references/stages/*.md. Do not hand-edit. -->",
        "",
        f"Internal workflow checkpoints live under `plugins/spit-roast/references/stages/` ({len(stage_paths)} runbooks) so harness menus stay uncluttered and idle prompt context stays small.",
        "",
        "## Stage Index",
        "",
        "| Stage | Title | Source |",
        "| :--- | :--- | :--- |",
    ]

    details: list[str] = []
    for path in stage_paths:
        _, body = extract_frontmatter(path)
        title, lead = extract_h1_and_lead(body)
        rel = str(path.relative_to(REPO_ROOT)).replace("\\", "/")
        sections = extract_sections(body)
        lines.append(f"| `{path.stem}` | {title} | {github_source_link(rel)} |")

        details.extend(
            [
                f"## `{path.stem}` — {title}",
                "",
                f"**Source:** {github_source_link(rel)}",
                "",
            ]
        )
        if lead:
            details.extend([lead, ""])
        if sections:
            details.append("**Sections:** " + ", ".join(f"`{heading}`" for heading, _ in sections))
            details.append("")

    lines.append("")
    lines.extend(details)
    return "\n".join(lines).rstrip() + "\n"


def generate_languages_page() -> str:
    """Build the Starlight reference page for bundled Tier 1 language profiles.

    Returns:
        Complete Markdown content for ``reference/languages.md``.
    """
    profile_paths = sorted((PLUGIN_ROOT / "references" / "languages").glob("*.md"))

    lines: list[str] = [
        "---",
        "title: Tier 1 Language Profiles",
        "description: Generated reference for bundled Tier 1 language profiles discovered dynamically by spit-roast.",
        "sidebar:",
        "  order: 3",
        "---",
        "",
        "<!-- Generated by scripts/gen_docs_reference.py from plugins/spit-roast/references/languages/*.md. Do not hand-edit. -->",
        "",
        f"Spit-Roast bundles **{len(profile_paths)} Tier 1 language profiles** under `plugins/spit-roast/references/languages/`. Skills enumerate these files dynamically at runtime rather than hardcoding a fixed language list.",
        "",
        "## Profile Matrix",
        "",
        "| Profile ID | Display Name | Default Doc Format | Doc Generators | Source |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]

    details: list[str] = []
    for path in profile_paths:
        meta, body = extract_frontmatter(path)
        profile_id = str(meta.get("id", path.stem))
        display_name = str(meta.get("display_name", profile_id))
        default_fmt = str(meta.get("default_doc_format", ""))
        generators = fmt_code_list(meta.get("doc_generators", []))
        rel = str(path.relative_to(REPO_ROOT)).replace("\\", "/")

        lines.append(
            f"| `{profile_id}` | {display_name} | `{default_fmt}` | {generators} | {github_source_link(rel)} |"
        )

        sections = extract_sections(body)
        section_names = ", ".join(f"`{heading}`" for heading, _ in sections)
        details.extend(
            [
                f"## {display_name} (`{profile_id}`)",
                "",
                f"- **Tier:** `{meta.get('tier', '1')}`",
                f"- **Languages:** {fmt_code_list(meta.get('languages', []))}",
                f"- **Manifests:** {fmt_code_list(meta.get('manifests', []))}",
                f"- **Extensions:** {fmt_code_list(meta.get('extensions', []))}",
                f"- **Shebangs:** {fmt_code_list(meta.get('shebangs', []))}",
                f"- **Doc formats:** {fmt_code_list(meta.get('doc_formats', []))}",
                f"- **Default doc format:** `{default_fmt}`",
                f"- **Doc generators:** {generators}",
                f"- **Contract sections:** {section_names}",
                f"- **Source:** {github_source_link(rel)}",
                "",
            ]
        )

    lines.append("")
    lines.extend(details)
    return "\n".join(lines).rstrip() + "\n"


def generate_tier2_packs_page() -> str:
    """Build the Starlight reference page for Tier 2 language packs and schema contract.

    Returns:
        Complete Markdown content for ``reference/tier2-packs.md``.
    """
    schema_path = PLUGIN_ROOT / "references" / "language-profile-schema.md"
    template_path = PLUGIN_ROOT / "references" / "language-profile.template.md"
    schema_rel = str(schema_path.relative_to(REPO_ROOT)).replace("\\", "/")
    template_rel = str(template_path.relative_to(REPO_ROOT)).replace("\\", "/")

    template_meta, template_body = extract_frontmatter(template_path)
    required_keys = list(template_meta.keys())
    required_sections = [heading for heading, _ in extract_sections(template_body)]

    lines: list[str] = [
        "---",
        "title: Tier 2 Packs & Profile Schema",
        "description: Generated reference for the four-layer Profile Resolution Chain, profile schema, and spit-roast-pack.json contract.",
        "sidebar:",
        "  order: 4",
        "---",
        "",
        "<!-- Generated by scripts/gen_docs_reference.py from plugins/spit-roast/references/language-profile-schema.md and language-profile.template.md. Do not hand-edit. -->",
        "",
        "Spit-Roast resolves language support from self-describing YAML-frontmatter Markdown profiles without requiring edits to core skills.",
        "",
        f"- **Schema source:** {github_source_link(schema_rel)}",
        f"- **Profile template:** {github_source_link(template_rel)}",
        "",
        "## Four-Layer Profile Resolution Chain",
        "",
        "Highest precedence wins when two profiles share the same `id`:",
        "",
        "1. **Target repository overrides:** `<target-repo>/.spit-roast/languages/*.md`",
        "2. **User-local extensions:** `~/.config/spit-roast/languages/*.md`",
        "3. **Installed Tier 2 language packs:** `~/.agents/plugins/spit-roast-lang-*/languages/*.md` (and sibling `spit-roast-lang-*` directories under active harness plugin roots)",
        "4. **Bundled Tier 1 profiles:** `<spit-roast-plugin-root>/references/languages/*.md`",
        "",
        "## Required Frontmatter Keys",
        "",
        "Extracted from `plugins/spit-roast/references/language-profile.template.md`:",
        "",
    ]
    for key in required_keys:
        lines.append(f"- `{key}`")

    lines.extend(
        [
            "",
            "## Required Body Sections",
            "",
            "Every Tier 1 or Tier 2 profile must include these six level-2 sections in order:",
            "",
        ]
    )
    for idx, heading in enumerate(required_sections, start=1):
        lines.append(f"{idx}. `## {heading}`")

    lines.extend(
        [
            "",
            "## Tier 2 Pack Layout (`spit-roast-lang-*`)",
            "",
            "External or community packs are pure Markdown and JSON (zero runtime code, MCP servers, or hooks):",
            "",
            "```text",
            "spit-roast-lang-<name>/",
            "├── spit-roast-pack.json",
            "├── languages/",
            "│   └── <id>.md",
            "└── README.md",
            "```",
            "",
            "Minimal `spit-roast-pack.json` manifest:",
            "",
            "```json",
            "{",
            '  "schema_version": 1,',
            '  "name": "spit-roast-lang-<name>",',
            '  "version": "0.1.0",',
            '  "description": "Tier 2 language profile pack for spit-roast",',
            '  "profiles": [',
            '    "languages/<id>.md"',
            "  ]",
            "}",
            "```",
            "",
            "Install a pack by cloning it into `~/.agents/plugins/spit-roast-lang-<name>` or symlinking its `languages/*.md` files into `~/.config/spit-roast/languages/`.",
        ]
    )
    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    """Generate all Starlight reference pages under ``site/src/content/docs/reference/``.

    Returns:
        Exit status code (``0`` on success).
    """
    plugin_manifest = json.loads((PLUGIN_ROOT / "plugin.json").read_text(encoding="utf-8"))
    version = str(plugin_manifest.get("version", "0.0.0"))

    REFERENCE_OUT.mkdir(parents=True, exist_ok=True)
    outputs = {
        "skills.md": generate_skills_page(version),
        "stages.md": generate_stages_page(),
        "languages.md": generate_languages_page(),
        "tier2-packs.md": generate_tier2_packs_page(),
    }

    for filename, content in outputs.items():
        target = REFERENCE_OUT / filename
        target.write_text(content, encoding="utf-8")
        print(f"Generated {target.relative_to(REPO_ROOT)}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
