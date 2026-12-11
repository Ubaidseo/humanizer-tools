#!/usr/bin/env python3
import json
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]

required = [
    root / "SKILL.md",
    root / "README.md",
    root / "CHANGELOG.md",
    root / "package.json",
    root / ".claude-plugin" / "plugin.json",
    root / ".cursor-plugin" / "plugin.json",
    root / "agents" / "openai.yaml",
]

missing = [str(path.relative_to(root)) for path in required if not path.is_file()]
if missing:
    print("Missing required files: " + ", ".join(missing))
    sys.exit(1)

for relative in [
    "package.json",
    ".claude-plugin/plugin.json",
    ".cursor-plugin/plugin.json",
]:
    with (root / relative).open(encoding="utf-8") as handle:
        json.load(handle)

skill = (root / "SKILL.md").read_text(encoding="utf-8")
if not skill.startswith("---\n"):
    print("SKILL.md must start with YAML front matter")
    sys.exit(1)

for match in re.finditer(r'^### ([0-9]+)\. ', skill, re.MULTILINE):
    number = int(match.group(1))
    if number < 1:
        print("Pattern numbers must start at 1")
        sys.exit(1)

metadata = (root / ".claude-plugin" / "plugin.json")
claude = json.loads(metadata.read_text(encoding="utf-8"))
package = json.loads((root / "package.json").read_text(encoding="utf-8"))
cursor = json.loads((root / ".cursor-plugin" / "plugin.json").read_text(encoding="utf-8"))

if not claude["version"] == cursor["version"]:
    print("Claude and Cursor plugin versions must match")
    sys.exit(1)

if package["name"] != "humanizer-tools":
    print("package.json name must be humanizer-tools")
    sys.exit(1)

print("Package validation passed")
