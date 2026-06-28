from fastapi import FastAPI
from app.api import auth, creators, brands

app = FastAPI(title="Creator OS API")

app.include_router(auth.router)
app.include_router(creators.router)
app.include_router(brands.router)


@app.get("/")
def read_root():
    return {"status": "ok", "message": "Creator OS backend is running"}