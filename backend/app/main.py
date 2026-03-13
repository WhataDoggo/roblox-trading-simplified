from fastapi import FastAPI
from backend.app.api import trade, items

app = FastAPI(title="Roblox Trading Simplified")

app.include_router(trade.router, prefix="/trade")
app.include_router(items.router, prefix="/items")

@app.get("/")
def root():
    return {"message": "RTS backend running"}