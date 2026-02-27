from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.routes.database import get_db
from app.models.transactions import Transaction

router = APIRouter(prefix="/transactions")

@router.get("/")
def get_transactions(db: Session = Depends(get_db)):
    return db.query(Transaction).all()

