#!/usr/bin/env python3
"""Check that the public skill package remains standalone and installable."""
from __future__ import annotations

import ast
import re
import sys
from pathlib import Path

import yaml


def validate(root: Path) -> list[str]:
    problems: list[str] = []
    skill_dirs = sorted(p for p in (root / "skills").iterdir() if p.is_dir())
    if len(skill_dirs) != 8:
        problems.append(f"Expected 8 skills, found {len(skill_dirs)}")
    for skill in skill_dirs:
        entry = skill / "SKILL.md"
        text = entry.read_text(encoding="utf-8")
        match = re.match(r"\A---\r?\n(.*?)\r?\n---", text, re.S)
        if not match:
            problems.append(f"{skill.name}: missing YAML frontmatter")
            continue
        meta = yaml.safe_load(match.group(1))
        if not isinstance(meta, dict):
            problems.append(f"{skill.name}: invalid metadata")
            continue
        if meta.get("name") != skill.name or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", skill.name):
            problems.append(f"{skill.name}: name does not match its directory")
        if not isinstance(meta.get("description"), str) or not 1 <= len(meta["description"]) <= 1024:
            problems.append(f"{skill.name}: invalid description")
        if not (skill / "LICENSE.txt").is_file():
            problems.append(f"{skill.name}: missing standalone license")
        ui_path = skill / "agents/openai.yaml"
        if not ui_path.is_file():
            problems.append(f"{skill.name}: missing interface metadata")
        else:
            ui = yaml.safe_load(ui_path.read_text(encoding="utf-8"))
            interface = ui.get("interface", {})
            if f"${skill.name}" not in interface.get("default_prompt", ""):
                problems.append(f"{skill.name}: invocation prompt has the wrong name")
        for file in skill.rglob("*"):
            if not file.is_file():
                continue
            if file.suffix == ".py":
                try:
                    ast.parse(file.read_text(encoding="utf-8"), filename=str(file))
                except SyntaxError as exc:
                    problems.append(f"{file.relative_to(root)}: {exc}")
            if file.suffix not in {".md", ".yaml", ".py", ".sh"}:
                continue
            contents = file.read_text(encoding="utf-8")
            for target in re.findall(r"\]\(([^)]+)\)", contents) if file.suffix == ".md" else []:
                if re.match(r"[a-z]+://|#|mailto:", target) or any(c in target for c in "{}<>"):
                    continue
                target = target.split("#", 1)[0]
                resolved = (file.parent / target).resolve()
                if target and (not resolved.exists() or not resolved.is_relative_to(skill.resolve())):
                    problems.append(f"{file.relative_to(root)}: unresolved or external local link {target}")
            if file.name == "SKILL.md":
                for target in re.findall(r"`((?:references|assets|scripts|eval-viewer|agents)/[^`\s]+)`", contents):
                    if any(c in target for c in "{}<>*") or target.endswith("/"):
                        continue
                    if not (skill / target).exists():
                        problems.append(f"{skill.name}: missing resource {target}")
            if re.search(r"ab-xqt|\bAB\b|zhiyue|职阅|珊瑚|需求通|shanhuyun|3as\.cn|anybuilder", contents, re.I):
                problems.append(f"{file.relative_to(root)}: internal suite marker remains")
            if re.search(r"(?<![A-Za-z])[A-Za-z]:[\\/]|/Users/[^/]+/|/home/[^/]+/|ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|-----BEGIN (?:RSA |OPENSSH |EC )?PRIVATE KEY", contents):
                problems.append(f"{file.relative_to(root)}: personal path or credential-like data")
    for required in ("LICENSE", "NOTICE", "README.md", "CHANGES.md"):
        if not (root / required).is_file():
            problems.append(f"Missing {required}")
    license_text = (root / "skills/skill-creator/LICENSE.txt").read_text(encoding="utf-8")
    if "Copyright 2026 Anthropic, PBC." not in license_text:
        problems.append("Required upstream copyright notice is missing")
    return problems


if __name__ == "__main__":
    errors = validate(Path(__file__).resolve().parents[1])
    for error in errors:
        print(f"ERROR: {error}")
    print(f"{'FAIL' if errors else 'PASS'}: 8 standalone skills, metadata, resources, licenses and public-package checks")
    sys.exit(bool(errors))
