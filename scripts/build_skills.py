#!/usr/bin/env python3
"""Build the unified skills/ directory from cloned upstream repos.

Walks each upstream, finds every SKILL.md, and copies the parent folder
into skills/<collection>/<skill-name>/. Adds:
  - LICENSE  (copied from upstream root if available)
  - SOURCE.md (attribution + upstream URL)
"""

from __future__ import annotations

import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UPSTREAMS = Path("/tmp/upstreams")
DEST = ROOT / "skills"

COLLECTIONS = [
    {
        "name": "anthropic",
        "title": "Anthropic Official Skills",
        "repo_dir": "anthropic-skills",
        "repo_url": "https://github.com/anthropics/skills",
        "skill_roots": ["skills"],
        "license_file": "LICENSE",
    },
    {
        "name": "superpowers",
        "title": "obra/superpowers",
        "repo_dir": "superpowers",
        "repo_url": "https://github.com/obra/superpowers",
        "skill_roots": ["skills"],
        "license_file": "LICENSE",
    },
    {
        "name": "composio",
        "title": "Composio Top-Level Skills",
        "repo_dir": "composio",
        "repo_url": "https://github.com/ComposioHQ/awesome-claude-skills",
        "skill_roots": ["."],
        "skill_max_depth": 1,
        "license_file": "LICENSE",
    },
    {
        "name": "composio-saas",
        "title": "Composio SaaS Automation Skills",
        "repo_dir": "composio",
        "repo_url": "https://github.com/ComposioHQ/awesome-claude-skills",
        "skill_roots": ["composio-skills"],
        "license_file": "LICENSE",
    },
    {
        "name": "scientific",
        "title": "K-Dense-AI Scientific Skills",
        "repo_dir": "scientific",
        "repo_url": "https://github.com/K-Dense-AI/claude-scientific-skills",
        "skill_roots": ["scientific-skills"],
        "license_file": "LICENSE.md",
    },
    {
        "name": "trailofbits",
        "title": "Trail of Bits Security Skills",
        "repo_dir": "trailofbits",
        "repo_url": "https://github.com/trailofbits/skills",
        "skill_roots": ["plugins"],
        "license_file": "LICENSE",
    },
    {
        "name": "expo",
        "title": "Expo Skills",
        "repo_dir": "expo",
        "repo_url": "https://github.com/expo/skills",
        "skill_roots": ["plugins"],
        "license_file": "LICENSE",
    },
    {
        "name": "hashicorp",
        "title": "HashiCorp Agent Skills",
        "repo_dir": "hashicorp",
        "repo_url": "https://github.com/hashicorp/agent-skills",
        "skill_roots": ["terraform", "packer"],
        "license_file": "LICENSE",
    },
]


def parse_frontmatter(skill_md: Path) -> dict:
    text = skill_md.read_text(encoding="utf-8", errors="replace")
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        return {}
    fm = text[3:end].strip()
    out = {}
    for line in fm.splitlines():
        m = re.match(r"^([A-Za-z0-9_-]+)\s*:\s*(.*)$", line)
        if m:
            key, val = m.group(1).strip(), m.group(2).strip()
            val = val.strip("'\"")
            out[key] = val
    return out


def copy_skill(src_dir: Path, dst_dir: Path) -> None:
    if dst_dir.exists():
        shutil.rmtree(dst_dir)
    shutil.copytree(src_dir, dst_dir, ignore=shutil.ignore_patterns(".git", "__pycache__", "*.pyc", "node_modules"))


def write_source_md(dst_dir: Path, collection_title: str, repo_url: str, rel_path: str, name: str, desc: str) -> None:
    content = f"""# Source

**Skill:** `{name}`

**Description:** {desc or '(no description)'}

**Collection:** {collection_title}

**Upstream repository:** {repo_url}

**Upstream path:** `{rel_path}`

This skill was imported from its upstream source. Refer to the upstream
repository's LICENSE for the terms under which this skill may be used,
modified, and redistributed. The original LICENSE file (if present in
the upstream) has been included alongside this SOURCE.md.
"""
    (dst_dir / "SOURCE.md").write_text(content, encoding="utf-8")


def find_skills(repo_root: Path, skill_roots: list[str], max_depth: int | None) -> list[Path]:
    out: list[Path] = []
    for root in skill_roots:
        base = repo_root if root == "." else repo_root / root
        if not base.exists():
            continue
        for p in base.rglob("SKILL.md"):
            if max_depth is not None:
                rel = p.relative_to(base)
                if len(rel.parts) - 1 > max_depth:
                    continue
            out.append(p.parent)
    seen = set()
    uniq = []
    for d in out:
        if d in seen:
            continue
        seen.add(d)
        uniq.append(d)
    return sorted(uniq)


def slugify(name: str) -> str:
    return re.sub(r"[^a-zA-Z0-9_-]+", "-", name).strip("-").lower()


def main() -> int:
    DEST.mkdir(parents=True, exist_ok=True)

    index_rows: list[tuple[str, str, str, str, str]] = []
    totals: dict[str, int] = {}

    for col in COLLECTIONS:
        repo_root = UPSTREAMS / col["repo_dir"]
        if not repo_root.exists():
            print(f"SKIP {col['name']}: {repo_root} not found", file=sys.stderr)
            continue

        col_dir = DEST / col["name"]
        col_dir.mkdir(parents=True, exist_ok=True)

        license_src = repo_root / col["license_file"]
        skill_dirs = find_skills(repo_root, col["skill_roots"], col.get("skill_max_depth"))
        print(f"[{col['name']}] {len(skill_dirs)} skills found")

        used_names: set[str] = set()
        count = 0
        for sd in skill_dirs:
            fm = parse_frontmatter(sd / "SKILL.md")
            name = fm.get("name") or sd.name
            slug = slugify(name) or slugify(sd.name)
            base_slug = slug
            n = 2
            while slug in used_names:
                slug = f"{base_slug}-{n}"
                n += 1
            used_names.add(slug)

            dst = col_dir / slug
            copy_skill(sd, dst)

            if license_src.exists():
                shutil.copy2(license_src, dst / "LICENSE")

            rel_upstream = str(sd.relative_to(repo_root))
            desc = fm.get("description", "")
            write_source_md(dst, col["title"], col["repo_url"], rel_upstream, name, desc)

            index_rows.append((col["name"], col["title"], slug, name, desc))
            count += 1

        totals[col["name"]] = count

    write_indexes(index_rows, totals)
    return 0


def write_indexes(rows: list[tuple[str, str, str, str, str]], totals: dict[str, int]) -> None:
    by_col: dict[str, list[tuple[str, str, str, str]]] = {}
    titles: dict[str, str] = {}
    for col_name, title, slug, name, desc in rows:
        by_col.setdefault(col_name, []).append((slug, name, desc, title))
        titles[col_name] = title

    total = sum(totals.values())
    lines: list[str] = []
    lines.append("# Unified Claude Code Agent Skills")
    lines.append("")
    lines.append(f"A consolidated collection of **{total} Claude Code Agent Skills**, imported from")
    lines.append("upstream community and official sources, with attribution and original LICENSE")
    lines.append("preserved per skill.")
    lines.append("")
    lines.append("## Collections")
    lines.append("")
    lines.append("| Collection | Skills | Source |")
    lines.append("| --- | --: | --- |")
    for col in COLLECTIONS:
        n = totals.get(col["name"], 0)
        if n == 0:
            continue
        lines.append(
            f"| [{col['title']}](./{col['name']}/) | {n} | [{col['repo_url']}]({col['repo_url']}) |"
        )
    lines.append("")
    lines.append("## How to use a skill")
    lines.append("")
    lines.append("Each skill lives at `skills/<collection>/<skill-name>/` with a `SKILL.md`")
    lines.append("manifest, supporting files, a `LICENSE` from upstream, and a `SOURCE.md`")
    lines.append("with attribution. Point Claude Code or your agent runtime at any skill")
    lines.append("directory you want to load.")
    lines.append("")
    lines.append("## Index by collection")
    lines.append("")
    for col in COLLECTIONS:
        items = by_col.get(col["name"], [])
        if not items:
            continue
        lines.append(f"### {col['title']} ({len(items)})")
        lines.append("")
        lines.append(f"_See [`./{col['name']}/`](./{col['name']}/) — [upstream]({col['repo_url']})_")
        lines.append("")
        for slug, name, desc, _ in sorted(items):
            d = (desc or "").replace("|", "\\|").replace("\n", " ")
            if len(d) > 200:
                d = d[:200].rstrip() + "..."
            lines.append(f"- [`{slug}`](./{col['name']}/{slug}/) — {d}")
        lines.append("")

    (DEST / "README.md").write_text("\n".join(lines), encoding="utf-8")

    flat_lines = ["# Master Skill Index", "", f"Total skills: **{total}**", ""]
    flat_lines.append("| Collection | Skill | Description |")
    flat_lines.append("| --- | --- | --- |")
    for col_name, title, slug, name, desc in sorted(rows):
        d = (desc or "").replace("|", "\\|").replace("\n", " ")
        if len(d) > 160:
            d = d[:160].rstrip() + "..."
        flat_lines.append(f"| {titles[col_name]} | [`{slug}`](./{col_name}/{slug}/) | {d} |")
    (DEST / "INDEX.md").write_text("\n".join(flat_lines), encoding="utf-8")


if __name__ == "__main__":
    sys.exit(main())
