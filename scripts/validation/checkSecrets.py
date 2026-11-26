from pathlib import Path
import os, re, sys
ROOT=Path(__file__).resolve().parents[2]
PATTERNS=[re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),re.compile(r"(?i)(?:aws_secret_access_key|api[_-]?key|access[_-]?token)\s*[:=]\s*['\"]?[A-Za-z0-9/+=_-]{24,}")]
PRUNE={".git","node_modules",".venv","target","dist",".next",".bazel-cache","deps","vendor","_build","build",".gradle",".swiftpm",".build"}
def violations(root: Path=ROOT) -> list[str]:
    issues=[]
    for current,dirs,files in os.walk(root):
        dirs[:]=[d for d in dirs if d not in PRUNE]
        for name in files:
            path=Path(current)/name
            if name.endswith("lock"): continue
            try: lines=path.read_text(encoding="utf-8").splitlines()
            except (UnicodeDecodeError,OSError): continue
            for number,line in enumerate(lines,1):
                if "local-only" in line or name==".env.example": continue
                if any(pattern.search(line) for pattern in PATTERNS): issues.append(f"{path.relative_to(root)}:{number}: possible secret material; inspect locally")
    return issues
if __name__=="__main__":
    issues=violations()
    for issue in issues: print(issue,file=sys.stderr)
    if issues: raise SystemExit(1)
    print("Repository secret-pattern scan passed; this does not replace a provider scan.")
