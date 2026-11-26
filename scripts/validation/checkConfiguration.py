from pathlib import Path
import json, subprocess, sys
ROOT=Path(__file__).resolve().parents[2]
for path in ROOT.rglob("*.json"):
    if any(part in {".git", "node_modules", "deps", ".venv", "build", "dist", "target", ".next", ".bazelbsp"} for part in path.parts): continue
    if not path.is_file(): continue
    try: json.loads(path.read_text())
    except Exception as exc: print(f"{path.relative_to(ROOT)}: invalid JSON: {exc}",file=sys.stderr); raise SystemExit(1)
subprocess.run(["docker","compose","-f",str(ROOT/"compose.yaml"),"config","--quiet"],check=True)
print("JSON and Docker Compose configuration checks passed.")
