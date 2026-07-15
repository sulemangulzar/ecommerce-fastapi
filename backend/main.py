from app.api.v1.router import router as api_v1_router
from fastapi import FastAPI

app = FastAPI()

app.include_router(api_v1_router, prefix="/api/v1")


@app.get("/")
async def health():
    return {"message": "Working"}
