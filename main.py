from fastapi import FastAPI
from app.routers import items

app = FastAPI(title="MyApp API", version="1.0.0")

app.include_router(items.router, prefix="/api")


@app.get("/")
def root():
    return {"message": "Welcome to MyApp API"}
