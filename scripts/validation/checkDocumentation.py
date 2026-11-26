from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
REQUIRED = [
    "AGENTS.md", "README.md", "ARCHITECTURE.md", "DEVELOPMENT.md", "CONTRIBUTING.md",
    "SECURITY.md", "STACK.md", "ROADMAP.md", "CHANGELOG.md",
    "docs/architecture/overview.md", "docs/architecture/ansofraStandard.md",
    "docs/engineering/phaseZeroReport.md", "docs/engineering/ci.md",
    "docs/engineering/healthChecks.md", "docs/engineering/platformSupport.md",
    "docs/engineering/initializationInventory.json",
]
LINK = re.compile(r"!?(?:\[[^\]]*\])\(([^)]+)\)")


def violations() -> list[str]:
    errors = [f"missing required documentation: {name}" for name in REQUIRED if not (ROOT / name).is_file()]
    for markdown in ROOT.rglob("*.md"):
        if any(part in {".git", "node_modules", ".venv", "target", "build", "dist", "deps", "_build"} for part in markdown.parts):
            continue
        content = markdown.read_text(encoding="utf-8")
        for target in LINK.findall(content):
            target = target.strip().split(maxsplit=1)[0].strip("<>")
            if not target or target.startswith(("https://", "http://", "mailto:", "#")):
                continue
            local = target.split("#", 1)[0].split("?", 1)[0]
            if not local:
                continue
            resolved = (markdown.parent / local).resolve()
            if not resolved.exists():
                errors.append(f"{markdown.relative_to(ROOT)}: broken local link {target}")
    return errors


if __name__ == "__main__":
    problems = violations()
    if problems:
        print("\n".join(problems), file=sys.stderr)
        raise SystemExit(1)
    print("Required documentation and local Markdown links are present.")
