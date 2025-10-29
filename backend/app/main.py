from fastapi import FastAPI
from app.api.routers import channels, ingest
from app.core.config import settings

app = FastAPI(title="IoT Gateway API", version="0.1.0")

app.include_router(channels.router, prefix="/channels", tags=["channels"])
app.include_router(ingest.router, prefix="", tags=["ingest"])


@app.get("/health")
def health():
    return {"status": "ok", "env": settings.ENV}
