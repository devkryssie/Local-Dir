from pydantic import BaseModel

class Withdraw(BaseModel):
    amount: float

