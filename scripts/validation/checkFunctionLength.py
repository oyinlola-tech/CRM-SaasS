from pathlib import Path
import ast
import os
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
LIMIT = 80
PRUNE = {".git", "node_modules", ".venv", "target", "dist", ".next", "deps", "vendor", "_build", "build", ".gradle", ".swiftpm", ".build", ".bazelbsp"}


def python_violations(path: Path) -> list[str]:
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    except SyntaxError as exc:
        return [f"{path.relative_to(ROOT)}:{exc.lineno}: Python parse failed: {exc.msg}"]
    issues = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            size = getattr(node, "end_lineno", node.lineno) - node.lineno + 1
            if size > LIMIT:
                issues.append(f"{path.relative_to(ROOT)}:{node.lineno}: function {node.name} is {size} lines (limit {LIMIT})")
    return issues


def main() -> int:
    issues = []
    for current, dirs, files in os.walk(ROOT):
        dirs[:] = [directory for directory in dirs if directory not in PRUNE]
        for filename in files:
            path = Path(current) / filename
            if path.suffix == ".py":
                issues.extend(python_violations(path))
    for issue in issues:
        print(issue, file=sys.stderr)
    if issues:
        return 1
    go_check = ROOT / "scripts/validation/go_function_length_check.go"
    subprocess.run(["go", "run", str(go_check)], cwd=ROOT, check=True)
    subprocess.run(["node", str(ROOT / "scripts/validation/tsFunctionLengthCheck.mjs")], cwd=ROOT, check=True)
    print("Python, Go, and TypeScript AST function-length checks passed (maximum 80 lines).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
