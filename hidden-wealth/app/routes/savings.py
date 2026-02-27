from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from app.routes.database import get_db
from app.models.savings import Savings
from app.schemas.savings import Withdraw

router = APIRouter(prefix="/savings")

@router.post("/withdraw")
def withdraw(data: Withdraw, db: Session = Depends(get_db)):
    savings = db.query(Savings).first()

    if savings.last_withdrawal_at:
        if datetime.utcnow() - savings.last_withdrawal_at < timedelta(days=30):
            raise HTTPException(403, "Withdrawal allowed once every month")

    savings.total_saved -= data.amount
    savings.last_withdrawal_at = datetime.utcnow()
    db.commit()

    return {"remaining": savings.total_saved}

