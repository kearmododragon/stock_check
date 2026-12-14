from fastapi import FastAPI

app = FastAPI(title="Bar Stock & Local Events Advisor")


@app.get("/")
def read_root() -> dict[str, str]:
    return {"status": "ok", "message": "Bar stock API is running"}