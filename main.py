from fastapi import FastAPI
from app.database import engine
from app import models
from app.routers import users, wallet, transactions

app = FastAPI(title="Wallet API", version="1.0")

# create tables
models.Base.metadata.create_all(bind=engine)

app.include_router(users.router)
app.include_router(wallet.router)
app.include_router(transactions.router)

@app.get("/", tags=["Health"])
def root():
    return {"status": "ok", "docs": "/docs", "redoc": "/redoc"}
