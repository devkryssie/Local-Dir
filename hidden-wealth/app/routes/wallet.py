from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.routes.database import get_db
from app.models.wallet import Wallet
from app.schemas.wallet import WalletFund

router = APIRouter(prefix="/wallet")

@router.post("/fund")
def fund_wallet(data: WalletFund, db: Session = Depends(get_db)):
    wallet = db.query(Wallet).first()
    wallet.balance += data.amount
    db.commit()
    return {"balance": wallet.balance}

