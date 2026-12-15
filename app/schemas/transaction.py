from pydantic import BaseModel, Field
from datetime import date
from decimal import Decimal
from typing import Literal


class TransactionCreate(BaseModel):
    user_id: int | None = None
    category_id: int | None = None
    amount: Decimal = Field(gt=0)
    transaction_type: Literal["Income", "Expense"]
    describe: str | None = None
    transaction_date: date

class TransactionUpdate(BaseModel):
    category_id: int | None = None
    amount: Decimal | None = Field(default=None, gt=0)
    transaction_type: Literal["Income", "Expense"] | None = None
    describe: str | None = None
    transaction_date: date | None = None

