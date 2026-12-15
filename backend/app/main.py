from fastapi import FastAPI

from app.api.routes.stock import router as stock_router

app = FastAPI(title="Bar Stock & Local Events Advisor")
app.include_router(stock_router)


@app.get("/")
def read_root() -> dict[str, str]:
    return {"status": "ok", "message": "Bar stock API is running"}