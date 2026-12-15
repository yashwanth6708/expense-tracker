from sqlalchemy import Column, Integer, String, Numeric, Text, Date, DateTime, ForeignKey
from sqlalchemy.sql import func

from app.database import Base


class Transaction(Base):
    __tablename__ = "transactions"

    transaction_id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, ForeignKey("users.user_id"), nullable=True)

    category_id = Column(Integer, ForeignKey("categories.category_id"), nullable=True)

    amount = Column(Numeric(10, 2), nullable=False)

    transaction_type = Column(String(20), nullable=False)

    describe = Column(Text, nullable=True)

    transaction_date = Column(Date, nullable=False)

    created_at = Column(DateTime, server_default=func.now())
