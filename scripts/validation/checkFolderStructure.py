from checkArchitecture import violations, ROOT
import sys
errors=violations(ROOT)
for error in errors: print(error,file=sys.stderr)
if errors: raise SystemExit(1)
expected=["apps/website","apps/dashboard","apps/platformAdmin","apps/developerPortal","apps/booking","apps/chatWidget","apps/ios","apps/android","apps/desktop","workers/dataProcessing","workers/notifications","packages/designTokens","packages/testing","packages/tooling","infrastructure/docker","infrastructure/environments","infrastructure/disasterRecovery"]
missing=[name for name in expected if not (ROOT/name).is_dir()]
if missing: print("Missing repository boundaries: "+", ".join(missing),file=sys.stderr); raise SystemExit(1)
print("Canonical application, worker, package, and infrastructure directories are present.")
