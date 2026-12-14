from fastapi import FastAPI

from app.routers.items import router as items_router

app = FastAPI(title="House Build Tracker")
app.include_router(items_router)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}

from fastapi.responses import FileResponse

@app.get("/", include_in_schema=False)
def read_index():
    return FileResponse("app/static/index.html")
