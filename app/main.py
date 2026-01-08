from fastapi import FastAPI
from app.routers import repos

app = FastAPI()

app.include_router(repos.router)

@app.get("/")
def root():
    return {"message": "FastAPI running"}
