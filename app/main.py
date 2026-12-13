from fastapi import FastAPI

from app.routers.items import router as items_router

app = FastAPI(title="House Build Tracker")
app.include_router(items_router)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
