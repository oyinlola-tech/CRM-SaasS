from pathlib import Path
import json, sys
ROOT=Path(__file__).resolve().parents[2]
def violations(root: Path=ROOT) -> list[str]:
    errors=[]; seen={}
    for path in list((root/"apps").glob("*/package.json"))+list((root/"packages").glob("*/package.json"))+[root/"package.json"]:
        data=json.loads(path.read_text()); name=data.get("name")
        if name in seen: errors.append(f"{path}: duplicate package name {name}; also in {seen[name]}")
        seen[name]=path
        if data.get("private") is not True: errors.append(f"{path}: application packages must be private until publication is approved")
        for section in ("dependencies","devDependencies","peerDependencies"):
            for package,version in data.get(section,{}).items():
                if version in {"*","latest"}: errors.append(f"{path}: {package} has unpinned version {version}")
    return errors
if __name__=="__main__":
    issues=violations()
    for issue in issues: print(issue,file=sys.stderr)
    if issues: raise SystemExit(1)
    print("Application package boundary and version-range checks passed.")
