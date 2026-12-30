# Entry point of the SmartMarket FastAPI backend
from fastapi import FastAPI
from .database import engine, Base
from . import models  # noqa: F401  (loads the table definitions)
from .routers import shops, items

app = FastAPI(title="SmartMarket API")

# Creates any missing tables in PostgreSQL when the server starts
Base.metadata.create_all(bind=engine)

app.include_router(shops.router)
app.include_router(items.router)


@app.get("/")
def home():
    return {"message": "SmartMarket backend is running"}