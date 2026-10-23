#!/usr/bin/env python3
"""Keep the standalone Codex package in sync with the Claude Code source."""

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def expected_files(root=ROOT):
    source = root / "claude/luck-inquisitor"
    skill = (source / "SKILL.md").read_text(encoding="utf-8")
    opening, header, body = skill.split("---\n", 2)
    if opening or header.splitlines().count("disable-model-invocation: true") != 1:
        raise ValueError("Expected one Claude Code manual-invocation field in frontmatter")
    header = "\n".join(
        line for line in header.splitlines() if line != "disable-model-invocation: true"
    )
    return {
        root / "codex/luck-inquisitor/SKILL.md": f"---\n{header}\n---\n{body}",
        root / "codex/luck-inquisitor/使用说明.md":
            (source / "使用说明.md").read_text(encoding="utf-8"),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check without writing files")
    args = parser.parse_args()
    different = []
    for target, content in expected_files().items():
        if target.exists() and target.read_text(encoding="utf-8") == content:
            continue
        different.append(target.relative_to(ROOT))
        if not args.check:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")
    if args.check and different:
        for path in different:
            print(f"Out of sync: {path}")
        return 1
    print("Packages in sync" if args.check else f"Updated {len(different)} package files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
