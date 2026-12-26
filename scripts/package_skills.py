#!/usr/bin/env python3
"""Package each skill as <name>.zip with the skill folder at the top level.

The layout (<name>/SKILL.md inside the archive) is what claude.ai expects when a
skill is uploaded under Customize > Skills.
"""

from __future__ import annotations

import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "plugins" / "hitechcloud" / "skills"
FIXED_TIME = (2026, 1, 1, 0, 0, 0)  # reproducible archives


def package(skill_dir: Path, out_dir: Path) -> Path:
    target = out_dir / f"{skill_dir.name}.zip"
    with zipfile.ZipFile(target, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(skill_dir.rglob("*")):
            if path.is_dir() or "__pycache__" in path.parts or path.suffix == ".pyc":
                continue
            arcname = f"{skill_dir.name}/{path.relative_to(skill_dir).as_posix()}"
            info = zipfile.ZipInfo(arcname, date_time=FIXED_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = (0o755 if path.stat().st_mode & 0o111 else 0o644) << 16
            archive.writestr(info, path.read_bytes())
    return target


def main() -> int:
    out_dir = Path(sys.argv[1] if len(sys.argv) > 1 else "dist").resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    skill_dirs = sorted(p for p in SKILLS.iterdir() if (p / "SKILL.md").is_file())
    if not skill_dirs:
        print("No skills found", file=sys.stderr)
        return 1
    for skill_dir in skill_dirs:
        print(package(skill_dir, out_dir))
    return 0


if __name__ == "__main__":
    sys.exit(main())
