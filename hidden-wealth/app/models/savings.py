from sqlalchemy import Column, Integer, Float, ForeignKey, DateTime
from app.routes.database import Base
from datetime import datetime

class Savings(Base):
    __tablename__ = "savings"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    total_saved = Column(Float, default=0.0)
    last_withdrawal_at = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

