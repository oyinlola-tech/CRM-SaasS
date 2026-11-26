from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[2]
arch=(ROOT/"docs/architecture/multiTenancy.md").read_text()
required=["organizationId", "workspaceId", "cellId"]
errors=[f"docs/architecture/multiTenancy.md: missing {value}" for value in required if value not in arch]
for path in [ROOT/"services/realtime/lib/realtime/user_socket.ex"]:
    if path.exists() and "do: :error" not in path.read_text(): errors.append(f"{path.relative_to(ROOT)}: unauthenticated socket must fail closed")
if errors:
    print("\n".join(errors),file=sys.stderr); raise SystemExit(1)
print("Tenant-context documentation and fail-closed realtime bootstrap checks passed. No tenant business operations exist yet.")
