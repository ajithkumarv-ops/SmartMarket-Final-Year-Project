# Entry point of the SmartMarket FastAPI backend
from fastapi import FastAPI

app = FastAPI(title="SmartMarket API")

@app.get("/")
def home():
    return {"message": "SmartMarket backend is running"}
