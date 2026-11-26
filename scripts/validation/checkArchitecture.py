from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
GO = {"controlPlane", "coreApi", "identity", "billing", "messaging", "webhookGateway", "automation", "aiGateway", "notifications", "voiceEngine"}
PYTHON = {"aiRuntime", "knowledgeEngine", "analytics"}
REQUIRED = ["apis", "configs", "constants", "controllers", "databases", "dtos", "enums", "errors", "events", "interfaces", "jobs", "lib", "loaders", "middlewares", "models", "policies", "presenters", "repositories", "routes", "services", "validators", "core", "utils"]

def violations(root: Path = ROOT) -> list[str]:
    errors = []
    services = root / "services"
    for name in sorted(p.name for p in services.iterdir() if p.is_dir()):
        base = services / name
        if (base / "modules").exists():
            errors.append(f"{base / 'modules'}: competing feature-first directory is prohibited")
        layers = REQUIRED if name in GO else ["apis", "configs", "constants", "controllers", "databases", "dtos", "enums", "errors", "events", "interfaces", "jobs", "loaders", "middlewares", "models", "policies", "repositories", "routes", "services", "core", "utils"]
        for layer in layers:
            path = base / "internal" / layer if name in GO else base / "lib" / name / layer if name == "realtime" else base / "src" / layer
            if not path.exists(): errors.append(f"{path}: required Ansofra layer is missing")
        if name in GO and not (base / "cmd/api/main.go").exists(): errors.append(f"{base / 'cmd/api/main.go'}: service entry point missing")
        if name in PYTHON and not (base / "pyproject.toml").exists(): errors.append(f"{base / 'pyproject.toml'}: Python manifest missing")
        if name not in GO | PYTHON | {"mediaEngine", "realtime"}: errors.append(f"{base}: service has no assigned language owner")
    if len(list(p for p in services.iterdir() if p.is_dir())) != 15: errors.append(f"{services}: expected exactly 15 service boundaries")
    return errors

if __name__ == "__main__":
    errors = violations()
    for error in errors: print(error, file=sys.stderr)
    if errors: raise SystemExit(1)
    print("Ansofra service-layer and ownership checks passed.")
