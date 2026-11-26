from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
SERVICES = ROOT / "services"
GO_SERVICES = [
    "controlPlane", "coreApi", "identity", "billing", "messaging",
    "webhookGateway", "automation", "aiGateway", "notifications", "voiceEngine",
]
PYTHON_SERVICES = {
    "aiRuntime": ("src/ai_runtime/main.py", "tests/test_health.py"),
    "knowledgeEngine": ("src/knowledge_engine/main.py", "tests/test_health.py"),
    "analytics": ("src/analytics/main.py", "tests/test_health.py"),
}


def violations() -> list[str]:
    errors = []
    for name in GO_SERVICES:
        base = SERVICES / name
        route = (base / "internal/routes/health_routes.go").read_text()
        test = (base / "internal/routes/health_routes_test.go").read_text()
        for endpoint in ("/health/live", "/health/ready"):
            if endpoint not in route:
                errors.append(f"{name}: missing route {endpoint}")
            if endpoint not in test:
                errors.append(f"{name}: health test does not cover {endpoint}")

    for name, (app_file, test_file) in PYTHON_SERVICES.items():
        app = (SERVICES / name / app_file).read_text()
        test = (SERVICES / name / test_file).read_text()
        for endpoint in ("/health/live", "/health/ready"):
            if endpoint not in app:
                errors.append(f"{name}: missing route {endpoint}")
            if endpoint not in test:
                errors.append(f"{name}: health test does not cover {endpoint}")

    rust = (SERVICES / "mediaEngine/src/health.rs").read_text()
    rust_test = (SERVICES / "mediaEngine/src/tests.rs").read_text()
    for endpoint in ("/health/live", "/health/ready"):
        if endpoint not in rust:
            errors.append(f"mediaEngine: missing route {endpoint}")
        if endpoint not in rust_test:
            errors.append(f"mediaEngine: health test does not cover {endpoint}")

    realtime = (SERVICES / "realtime/lib/realtime/router.ex").read_text()
    realtime_test = (SERVICES / "realtime/test/realtime/router_test.exs").read_text()
    for endpoint in ("/health/live", "/health/ready"):
        if endpoint not in realtime:
            errors.append(f"realtime: missing route {endpoint}")
        if endpoint not in realtime_test:
            errors.append(f"realtime: health test does not cover {endpoint}")

    for name in ("website", "booking"):
        route = (ROOT / "apps" / name / "app/api/health/route.ts").read_text()
        test = (ROOT / "apps" / name / "app/api/health/route.test.ts").read_text()
        if not re.search(r"status:\s*['\"]ready['\"]", route) or "NextResponse.json" not in route:
            errors.append(f"{name}: readiness route is missing its non-sensitive JSON response")
        if "status).toBe(200)" not in test or not re.search(r"status:\s*['\"]ready['\"]", test):
            errors.append(f"{name}: readiness route test is incomplete")

    for name in ("dashboard", "platformAdmin", "developerPortal", "chatWidget", "desktop"):
        path = ROOT / "apps" / name / "public/healthz.json"
        valid = False
        if path.is_file():
            try:
                valid = json.loads(path.read_text()).get("status") == "ready"
            except json.JSONDecodeError:
                pass
        if not valid:
            errors.append(f"{name}: static health asset is missing or invalid")
    return errors


if __name__ == "__main__":
    problems = violations()
    if problems:
        print("\n".join(problems), file=sys.stderr)
        raise SystemExit(1)
    print("All backend services and deployable web frontends expose their documented health probes.")
