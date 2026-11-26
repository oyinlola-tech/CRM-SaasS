from fastapi import FastAPI

app = FastAPI(title="aiRuntime", docs_url=None, redoc_url=None)


@app.get("/health/live")
def live() -> dict[str, str]:
    return {"service": "aiRuntime", "status": "live"}


@app.get("/health/ready")
def ready() -> dict[str, str]:
    return {"service": "aiRuntime", "status": "ready"}
