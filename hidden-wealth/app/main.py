from fastapi import FastAPI
from app.routes.database import Base, engine
from app.routes import auth, wallet, savings, transactions

Base.metadata.create_all(bind=engine)

app = FastAPI(title="HiddenWealth")

app.include_router(auth.router)
app.include_router(wallet.router)
app.include_router(savings.router)
app.include_router(transactions.router)

