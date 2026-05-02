from fastapi import FastAPI
from . import models
from .database import engine
from .routers import assets, auth, clients, payments, transactions

models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Backend API",
    description="API for enabling core functionalities of the brokerage system, including asset management, client operations, and transaction processing.",
    version="1.0.0"
)

app.include_router(assets.router)
app.include_router(auth.router)
app.include_router(clients.router)
app.include_router(payments.router)
app.include_router(transactions.router)

@app.get("/", tags=["Healthcheck"])
def read_root():
    return {"status": "ok", "message": "is running"}