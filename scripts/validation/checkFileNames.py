from pathlib import Path
import os, re, sys
ROOT=Path(__file__).resolve().parents[2]
PRUNE={".git","node_modules",".venv","target","dist",".next",".bazel-cache"}
issues=[]
for current,dirs,files in os.walk(ROOT):
    dirs[:]=[d for d in dirs if d not in PRUNE]
    for name in files:
        path=Path(current)/name
        if path.suffix==".go" and not re.fullmatch(r"[a-z][a-z0-9_]*\.go",name): issues.append(f"{path.relative_to(ROOT)}: Go filenames must use snake_case")
        is_validation_checker = path.parent == ROOT/"scripts/validation" and re.fullmatch(r"check[A-Z][A-Za-z]+\.py",name)
        if path.suffix==".py" and name!="__init__.py" and not is_validation_checker and not re.fullmatch(r"[a-z][a-z0-9_]*\.py",name): issues.append(f"{path.relative_to(ROOT)}: Python modules must use snake_case (validation checkers use checkCamelCase.py)")
for issue in issues: print(issue,file=sys.stderr)
if issues: raise SystemExit(1)
print("Language-specific file naming checks passed.")
