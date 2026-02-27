from sqlalchemy import Column, Float, Integer, String, Enum, DateTime, ForeignKey, func
from sqlalchemy.orm import relationship
from app.routes.database import Base

class Wallet(Base):
    __tablename__ = "wallet"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    balance = Column(Float, primary_key=True, index=True)
