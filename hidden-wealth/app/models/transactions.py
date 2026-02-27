from sqlalchemy import Column, Integer, Float, String, ForeignKey, DateTime
from app.routes.database import Base
from datetime import datetime

class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    amount = Column(Float)
    type = Column(String(255))
    created_at = Column(DateTime, default=datetime.utcnow)

