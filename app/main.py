from fastapi import FastAPI
from app.api import auth

app = FastAPI(title="Creator OS API")

app.include_router(auth.router)


@app.get("/")
def read_root():
    return {"status": "ok", "message": "Creator OS backend is running"}