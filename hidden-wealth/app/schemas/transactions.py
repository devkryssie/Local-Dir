from pydantic import BaseModel
from datetime import datetime

class TransactionOut(BaseModel):
    amount: float
    type: str
    created_at: datetime

