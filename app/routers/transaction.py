from sqlalchemy import func, case
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import Transaction, Category, User
from app.schemas.transaction import TransactionCreate, TransactionUpdate
from app.auth import get_current_user


router = APIRouter(
    prefix="/transactions",
    tags=["Transactions"]
)


# Database connection dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# 1. Add a new transaction
@router.post("/")
def create_transaction(
    transaction: TransactionCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    new_transaction = Transaction(
        user_id=current_user.user_id,
        category_id=transaction.category_id,
        amount=transaction.amount,
        transaction_type=transaction.transaction_type,
        describe=transaction.describe,
        transaction_date=transaction.transaction_date
    )

    try:
        db.add(new_transaction)
        db.commit()
        db.refresh(new_transaction)

        return {
            "message": "Transaction added successfully",
            "transaction_id": new_transaction.transaction_id
        }

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Could not save transaction"
        )


# 2. Get transactions belonging to logged-in user
@router.get("/")
def get_transactions(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    transactions = db.query(
        Transaction,
        Category.category_name
    ).outerjoin(
        Category,
        Transaction.category_id == Category.category_id
    ).filter(
        Transaction.user_id == current_user.user_id
    ).order_by(
        Transaction.transaction_date.desc()
    ).all()

    result = []

    for transaction, category_name in transactions:
        result.append({
            "transaction_id": transaction.transaction_id,
            "amount": transaction.amount,
            "transaction_type": transaction.transaction_type,
            "category_id": transaction.category_id,
            "category_name": category_name,
            "describe": transaction.describe,
            "transaction_date": transaction.transaction_date
        })

    return result


# 3. Get income and expense summary
@router.get("/summary")
def get_transaction_summary(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    result = db.query(
        func.coalesce(
            func.sum(
                case(
                    (Transaction.transaction_type == "Income", Transaction.amount),
                    else_=0
                )
            ), 0
        ).label("total_income"),

        func.coalesce(
            func.sum(
                case(
                    (Transaction.transaction_type == "Expense", Transaction.amount),
                    else_=0
                )
            ), 0
        ).label("total_expenses")

    ).filter(
        Transaction.user_id == current_user.user_id
    ).one()

    total_income = result.total_income
    total_expenses = result.total_expenses

    balance = total_income - total_expenses

    return {
        "total_income": total_income,
        "total_expenses": total_expenses,
        "balance": balance
    }


# 4. Update a transaction
@router.put("/{transaction_id}")
def update_transaction(
    transaction_id: int,
    transaction: TransactionUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    existing_transaction = db.query(Transaction).filter(
        Transaction.transaction_id == transaction_id,
        Transaction.user_id == current_user.user_id
    ).first()

    if existing_transaction is None:
        raise HTTPException(
            status_code=404,
            detail="Transaction not found"
        )

    update_data = transaction.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(existing_transaction, key, value)

    try:
        db.commit()
        db.refresh(existing_transaction)

        return {
            "message": "Transaction updated successfully",
            "transaction_id": existing_transaction.transaction_id
        }

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Could not update transaction"
        )


# 5. Delete a transaction
@router.delete("/{transaction_id}")
def delete_transaction(
    transaction_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    existing_transaction = db.query(Transaction).filter(
        Transaction.transaction_id == transaction_id,
        Transaction.user_id == current_user.user_id
    ).first()

    if existing_transaction is None:
        raise HTTPException(
            status_code=404,
            detail="Transaction not found"
        )

    db.delete(existing_transaction)
    db.commit()

    return {
        "message": "Transaction deleted successfully",
        "transaction_id": transaction_id
    }
