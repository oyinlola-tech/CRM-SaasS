from fastapi import FastAPI

app = FastAPI(title="analytics", docs_url=None, redoc_url=None)


@app.get("/health/live")
def live() -> dict[str, str]:
    return {"service": "analytics", "status": "live"}


@app.get("/health/ready")
def ready() -> dict[str, str]:
    return {"service": "analytics", "status": "ready"}
