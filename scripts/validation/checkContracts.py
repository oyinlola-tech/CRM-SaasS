from pathlib import Path
import subprocess
import sys
ROOT=Path(__file__).resolve().parents[2]
source=ROOT/"packages/contracts/openapi/health.yaml"
target=ROOT/"packages/sdkTypeScript/src/health.ts"
if not source.is_file(): print(f"{source}: source contract is missing",file=sys.stderr); raise SystemExit(1)
subprocess.run(["pnpm","exec","openapi-typescript",str(source),"-o",str(target)],cwd=ROOT,check=True)
subprocess.run(["pnpm", "exec", "prettier", "--write", str(target)], cwd=ROOT, check=True)
if not target.is_file() or target.stat().st_size == 0: print(f"{target}: generated TypeScript contract is empty",file=sys.stderr); raise SystemExit(1)
print("OpenAPI TypeScript contract generation completed.")
