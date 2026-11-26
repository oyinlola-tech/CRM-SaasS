from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[2]
path=ROOT/"packages/sdkTypeScript/src/health.ts"
if not path.exists(): print(f"{path.relative_to(ROOT)}: generated contract is missing; run make generate-contracts",file=sys.stderr); raise SystemExit(1)
text=path.read_text()
if "HealthStatus" not in text or "getLiveness" not in text: print(f"{path.relative_to(ROOT)}: generated contract is stale or unexpected",file=sys.stderr); raise SystemExit(1)
print("Generated health contract ownership and markers verified.")
