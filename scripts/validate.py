#!/usr/bin/env python3
"""
Checks the collection for problems that would silently break skills.
Runs on every push (see .github/workflows/validate.yml) and locally:

    python3 scripts/validate.py

Checks:
1. Every skills/<name>/SKILL.md has valid frontmatter: name == folder name,
   name format, description present and <= 1024 characters.
2. Every skill's references/locales.md is identical to shared/locales.md, and
   references/natural-writing.md matches shared/natural-writing.md where a skill uses it.
3. No em-dashes in skill files (house rule for all user-facing drafts).
"""
from pathlib import Path
import re
import sys

import yaml

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
SHARED_LOCALES = ROOT / "shared" / "locales.md"
SHARED_WRITING = ROOT / "shared" / "natural-writing.md"
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")

errors = []


def err(path, msg):
    errors.append(f"{path.relative_to(ROOT)}: {msg}")


shared = SHARED_LOCALES.read_text(encoding="utf-8")
shared_writing = SHARED_WRITING.read_text(encoding="utf-8")

for skill_dir in sorted(p for p in SKILLS.iterdir() if p.is_dir()):
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists():
        err(skill_dir, "missing SKILL.md")
        continue

    text = skill_md.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        err(skill_md, "no frontmatter block (--- ... ---) at the top")
    else:
        try:
            fm = yaml.safe_load(m.group(1)) or {}
        except yaml.YAMLError as e:
            err(skill_md, f"frontmatter is not valid YAML (tip: quote the description): {e}")
            fm = None
        if fm is not None:
            name = fm.get("name")
            desc = fm.get("description")
            if name != skill_dir.name:
                err(skill_md, f"name '{name}' must match folder name '{skill_dir.name}'")
            if not name or not NAME_RE.match(str(name)) or len(str(name)) > 64:
                err(skill_md, "name must be lowercase letters, digits and hyphens, max 64 chars")
            if not desc or not isinstance(desc, str):
                err(skill_md, "description is missing")
            elif len(desc) > 1024:
                err(skill_md, f"description is {len(desc)} chars, max is 1024")

    locales = skill_dir / "references" / "locales.md"
    if not locales.exists():
        err(skill_dir, "missing references/locales.md (run scripts/sync-shared.sh)")
    elif locales.read_text(encoding="utf-8") != shared:
        err(locales, "differs from shared/locales.md (run scripts/sync-shared.sh)")

    writing = skill_dir / "references" / "natural-writing.md"
    if "references/natural-writing.md" in text:
        if not writing.exists():
            err(skill_dir, "SKILL.md uses references/natural-writing.md but the file is missing (run scripts/sync-shared.sh)")
        elif writing.read_text(encoding="utf-8") != shared_writing:
            err(writing, "differs from shared/natural-writing.md (run scripts/sync-shared.sh)")

    for md in skill_dir.rglob("*.md"):
        for i, line in enumerate(md.read_text(encoding="utf-8").splitlines(), 1):
            if "—" in line:
                err(md, f"line {i}: em-dash found, use a comma, colon or a new sentence")

if errors:
    print("Validation failed:\n")
    for e in errors:
        print(f"  - {e}")
    sys.exit(1)

print(f"All {sum(1 for p in SKILLS.iterdir() if p.is_dir())} skills are valid.")
