from pathlib import Path
import os, sys
ROOT=Path(__file__).resolve().parents[2]
EXTENSIONS={".go", ".py", ".rs", ".ex", ".exs", ".ts", ".tsx", ".js", ".jsx", ".swift", ".kt", ".kts"}
PRUNE={".git", "node_modules", ".venv", "target", "dist", ".next", ".bazel-cache", "deps", "vendor", "_build", "build", ".gradle", ".swiftpm", ".build"}
LIMIT=250
def violations(root: Path=ROOT) -> list[str]:
    issues=[]
    for current, dirs, files in os.walk(root):
        dirs[:]=[d for d in dirs if d not in PRUNE]
        for name in files:
            path=Path(current)/name
            if path.suffix not in EXTENSIONS: continue
            try: count=sum(1 for _ in path.open(encoding="utf-8"))
            except UnicodeDecodeError: continue
            if count>LIMIT: issues.append(f"{path.relative_to(root)}: {count} lines exceeds {LIMIT}; split by responsibility")
    return issues
if __name__=="__main__":
    result=violations()
    for issue in result: print(issue,file=sys.stderr)
    if result: raise SystemExit(1)
    print(f"Source file length check passed (maximum {LIMIT} lines).")
