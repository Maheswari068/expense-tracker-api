from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Expense, Category
from app.schemas import ExpenseCreate, ExpenseResponse, ExpenseUpdate
from sqlalchemy.exc import IntegrityError
from sqlalchemy import func
from datetime import date

router = APIRouter(
    prefix="/expenses",
    tags=["Expenses"]
)
summary_router = APIRouter(tags=["Summary"])

@router.get("/", response_model=list[ExpenseResponse])
def get_expenses(
    category_id: int | None = None,
    from_date: date | None = None,
    to_date: date | None = None,
    db: Session = Depends(get_db)
):
    query = db.query(Expense)

    if category_id is not None:
        query = query.filter(
            Expense.category_id == category_id
        )

    if from_date is not None:
        query = query.filter(
            Expense.spent_on >= from_date
        )

    if to_date is not None:
        query = query.filter(
            Expense.spent_on <= to_date
        )

    return query.all()

@router.post("/", response_model=ExpenseResponse, status_code=201)
def create_expense(
    expense: ExpenseCreate,
    db: Session = Depends(get_db)
):
    new_expense = Expense(
        amount=expense.amount,
        description=expense.description,
        spent_on=expense.spent_on,
        category_id=expense.category_id
    )

    db.add(new_expense)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=404,
            detail="Category not found"
        )

    db.refresh(new_expense)

    return new_expense

@router.put("/{expense_id}", response_model=ExpenseResponse)
def update_expense(
    expense_id: int,
    expense: ExpenseUpdate,
    db: Session = Depends(get_db)
):
    existing_expense = db.query(Expense).filter(
        Expense.id == expense_id
    ).first()

    if not existing_expense:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    existing_expense.amount = expense.amount
    existing_expense.description = expense.description
    existing_expense.spent_on = expense.spent_on
    existing_expense.category_id = expense.category_id

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=404,
            detail="Category not found"
        )

    db.refresh(existing_expense)

    return existing_expense

@router.delete("/{expense_id}", status_code=204)
def delete_expense(
    expense_id: int,
    db: Session = Depends(get_db)
):
    expense = db.query(Expense).filter(
        Expense.id == expense_id
    ).first()

    if not expense:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    db.delete(expense)
    db.commit()

    return None

@summary_router.get("/summary")
def get_monthly_summary(
    month: str,
    db: Session = Depends(get_db)
):
    try:
        year, month_number = map(int, month.split("-"))
        start_date = date(year, month_number, 1)

        if month_number == 12:
            end_date = date(year + 1, 1, 1)
        else:
            end_date = date(year, month_number + 1, 1)

    except ValueError:
        raise HTTPException(
            status_code=400,
            detail="Month must be in YYYY-MM format"
        )

    expenses = db.query(
        Category.name,
        func.sum(Expense.amount).label("total")
    ).join(
        Expense, Expense.category_id == Category.id
    ).filter(
        Expense.spent_on >= start_date,
        Expense.spent_on < end_date
    ).group_by(
        Category.name
    ).all()

    total = sum(item.total for item in expenses)

    breakdown = [
        {
            "category": item.name,
            "amount": item.total,
            "percentage": round(item.total / total * 100, 2)
        }
        for item in expenses
    ] if total > 0 else []

    return {
        "month": month,
        "total": total,
        "breakdown": breakdown
    }