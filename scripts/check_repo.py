#!/usr/bin/env python3
"""Repository checks for hitechcloud-skills (standard library only).

1. marketplace.json, plugin.json and .mcp.json parse and carry the required fields.
2. Every skill directory has a SKILL.md whose frontmatter follows the Agent Skills
   specification and the claude.ai upload rules.
3. Relative links in Markdown files point to files that exist.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
MARKETPLACE = ROOT / ".claude-plugin" / "marketplace.json"
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
# Fields accepted by the Agent Skills spec and by claude.ai skill uploads.
ALLOWED_SKILL_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")

errors: list[str] = []


def fail(message: str) -> None:
    errors.append(message)


def load_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as err:
        fail(f"{path.relative_to(ROOT)}: invalid JSON ({err})")
        return None


def parse_frontmatter(text: str) -> tuple[dict[str, Any], str] | None:
    """Parse SKILL.md frontmatter. Uses PyYAML when installed (CI), else a strict subset."""
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---\n", 4)
    if end == -1:
        return None
    block = text[4:end]
    try:
        import yaml  # type: ignore[import-untyped]
    except ImportError:
        return parse_subset(block), text[end + 5 :]
    try:
        loaded = yaml.safe_load(block)
    except yaml.YAMLError as err:
        raise ValueError(str(err).replace("\n", " ")) from err
    if not isinstance(loaded, dict):
        raise ValueError("frontmatter is not a mapping")
    return loaded, text[end + 5 :]


def parse_subset(block: str) -> dict[str, Any]:
    """Fallback parser: scalars plus one-level maps; rejects ': ' in plain scalars like YAML does."""
    data: dict[str, Any] = {}
    current_map: dict[str, str] | None = None
    for raw in block.splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        if raw.startswith((" ", "\t")):
            if current_map is None:
                raise ValueError(f"unexpected indented line: {raw!r}")
            key, sep, value = raw.strip().partition(":")
            if not sep:
                raise ValueError(f"bad map entry: {raw!r}")
            current_map[key.strip()] = unquote(value.strip())
            continue
        key, sep, value = raw.partition(":")
        if not sep:
            raise ValueError(f"bad line: {raw!r}")
        key, value = key.strip(), value.strip()
        if value == "":
            current_map = {}
            data[key] = current_map
        else:
            if value[0] not in "\"'" and (": " in value or value.endswith(":") or " #" in value):
                raise ValueError(f"plain scalar for '{key}' contains ': ' or ' #'; quote it")
            current_map = None
            data[key] = unquote(value)
    return data


def unquote(value: str) -> str:
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    return value


def check_skill(skill_dir: Path) -> None:
    rel = skill_dir.relative_to(ROOT)
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        fail(f"{rel}: missing SKILL.md")
        return
    text = skill_md.read_text(encoding="utf-8")
    try:
        parsed = parse_frontmatter(text)
    except ValueError as err:
        fail(f"{rel}/SKILL.md: frontmatter error ({err})")
        return
    if parsed is None:
        fail(f"{rel}/SKILL.md: frontmatter must start on line 1 with '---' and be closed by '---'")
        return
    meta, body = parsed
    unknown = set(meta) - ALLOWED_SKILL_KEYS
    if unknown:
        fail(f"{rel}/SKILL.md: frontmatter keys not allowed for portable skills: {sorted(unknown)}")
    name = meta.get("name")
    if not isinstance(name, str) or not NAME_RE.match(name) or len(name) > 64:
        fail(f"{rel}/SKILL.md: name must be 1-64 chars of a-z, 0-9 and single hyphens")
    elif name != skill_dir.name:
        fail(f"{rel}/SKILL.md: name '{name}' does not match directory '{skill_dir.name}'")
    description = meta.get("description")
    if not isinstance(description, str) or not description.strip():
        fail(f"{rel}/SKILL.md: description is required")
    elif len(description) > 1024:
        fail(f"{rel}/SKILL.md: description is {len(description)} chars (max 1024)")
    elif "<" in description or ">" in description:
        fail(f"{rel}/SKILL.md: description must not contain angle brackets")
    compatibility = meta.get("compatibility")
    if compatibility is not None and (not isinstance(compatibility, str) or len(compatibility) > 500):
        fail(f"{rel}/SKILL.md: compatibility must be a string of at most 500 chars")
    if "metadata" in meta and not isinstance(meta["metadata"], dict):
        fail(f"{rel}/SKILL.md: metadata must be a map of strings")
    if len(text.splitlines()) > 500:
        fail(f"{rel}/SKILL.md: keep SKILL.md under 500 lines")
    if not body.strip():
        fail(f"{rel}/SKILL.md: body is empty")


def check_plugin(entry: dict[str, Any]) -> None:
    source = entry.get("source")
    if not isinstance(source, str) or not source.startswith("./") or ".." in source:
        fail(f"marketplace plugin '{entry.get('name')}': source must be a ./relative path inside the repo")
        return
    plugin_root = ROOT / source
    manifest = load_json(plugin_root / ".claude-plugin" / "plugin.json")
    if not isinstance(manifest, dict):
        return
    if manifest.get("name") != entry.get("name"):
        fail(f"{source}: plugin.json name '{manifest.get('name')}' != marketplace entry '{entry.get('name')}'")
    for key in ("version", "description", "author", "license"):
        if key not in manifest:
            fail(f"{source}/.claude-plugin/plugin.json: missing '{key}'")
    mcp_path = plugin_root / ".mcp.json"
    if mcp_path.exists():
        mcp = load_json(mcp_path)
        servers = mcp.get("mcpServers") if isinstance(mcp, dict) else None
        if not isinstance(servers, dict) or not servers:
            fail(f"{source}/.mcp.json: needs a non-empty 'mcpServers' object")
        else:
            for name, cfg in servers.items():
                url = cfg.get("url", "")
                if cfg.get("type") == "http" and not str(url).startswith("https://"):
                    fail(f"{source}/.mcp.json: server '{name}' must use an https URL")
                if "headers" in cfg:
                    fail(f"{source}/.mcp.json: server '{name}' must not ship headers (use OAuth)")
    skills_dir = plugin_root / "skills"
    skill_dirs = sorted(p for p in skills_dir.iterdir() if p.is_dir()) if skills_dir.is_dir() else []
    if not skill_dirs:
        fail(f"{source}: no skills found")
    for skill_dir in skill_dirs:
        check_skill(skill_dir)
    for folder in ("commands", "agents"):
        for md in sorted((plugin_root / folder).glob("*.md")):
            try:
                parsed = parse_frontmatter(md.read_text(encoding="utf-8"))
            except ValueError as err:
                fail(f"{md.relative_to(ROOT)}: frontmatter error ({err})")
                continue
            if parsed is None or not parsed[0].get("description"):
                fail(f"{md.relative_to(ROOT)}: frontmatter with a description is required")


def check_links() -> None:
    for md in sorted(ROOT.rglob("*.md")):
        if any(part in {".git", "node_modules", "dist"} for part in md.parts):
            continue
        text = md.read_text(encoding="utf-8")
        text = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
        for target in LINK_RE.findall(text):
            if re.match(r"^[a-z][a-z0-9+.-]*:", target) or target.startswith("#"):
                continue
            path = target.split("#", 1)[0]
            if path and not (md.parent / path).exists():
                fail(f"{md.relative_to(ROOT)}: broken link '{target}'")


def check_catalogue(skill_names: set[str]) -> None:
    catalogue = load_json(ROOT / "catalogue.json")
    if not isinstance(catalogue, dict):
        return
    for key in ("endpoints", "skills", "repositories"):
        if key not in catalogue:
            fail(f"catalogue.json: missing '{key}'")
    listed = {s.get("name") for s in catalogue.get("skills", [])}
    if listed != skill_names:
        fail(f"catalogue.json: skills differ from the skills folder: {sorted(listed ^ skill_names)}")
    for repo in catalogue.get("repositories", []):
        if not str(repo.get("url", "")).startswith("https://github.com/hitechcloudvn/"):
            fail(f"catalogue.json: repository {repo.get('name')!r} needs a github.com/hitechcloudvn URL")
    llms = ROOT / "llms.txt"
    if not llms.is_file() or not llms.read_text(encoding="utf-8").startswith("# "):
        fail("llms.txt: missing or does not start with a '# ' title")


def main() -> int:
    marketplace = load_json(MARKETPLACE)
    if isinstance(marketplace, dict):
        for key in ("name", "owner", "plugins"):
            if key not in marketplace:
                fail(f"marketplace.json: missing '{key}'")
        if marketplace.get("name") != "hitechcloud":
            fail("marketplace.json: name must be 'hitechcloud'")
        for entry in marketplace.get("plugins", []):
            if not NAME_RE.match(str(entry.get("name", ""))):
                fail(f"marketplace.json: bad plugin name {entry.get('name')!r}")
            check_plugin(entry)
    skills_root = ROOT / "plugins" / "hitechcloud" / "skills"
    check_catalogue({p.name for p in skills_root.iterdir() if p.is_dir()} if skills_root.is_dir() else set())
    check_links()
    if errors:
        for message in errors:
            print(f"ERROR: {message}")
        print(f"\n{len(errors)} problem(s) found.")
        return 1
    print("All repository checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
