
import strawberry
from datetime import date
from sqlalchemy.orm import Session
from app.models import Expense, Category


@strawberry.type
class CategoryType:
    id: int
    name: str

    @strawberry.field
    def expenses(
        self,
        info: strawberry.Info
    ) -> list["ExpenseType"]:

        db: Session = info.context["db"]

        expenses = db.query(Expense).filter(
            Expense.category_id == self.id
        ).all()

        return [
            ExpenseType(
                id=expense.id,
                amount=expense.amount,
                description=expense.description,
                spent_on=expense.spent_on,
                category_id=expense.category_id,
                category=CategoryType(
                    id=expense.category.id,
                    name=expense.category.name
                )
            )
            for expense in expenses
        ]


@strawberry.type
class ExpenseType:
    id: int
    amount: float
    description: str
    spent_on: date
    category_id: int
    category: CategoryType
    #hidden_charge: strawberry.Private[int]

    @strawberry.field
    def category_name(self) -> str:
        return self.category.name


@strawberry.type
class Query:

    @strawberry.field
    def expenses(
        self,
        info: strawberry.Info,
        category_id: int | None = None,
        from_date: date | None = None,
        to_date: date | None = None
    ) -> list[ExpenseType]:

        db: Session = info.context["db"]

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

        expenses = query.all()

        return [
            ExpenseType(
                id=expense.id,
                amount=expense.amount,
                description=expense.description,
                spent_on=expense.spent_on,
                category_id=expense.category_id,
                category=CategoryType(
                    id=expense.category.id,
                    name=expense.category.name
                )
            )
            for expense in expenses
        ]

    @strawberry.field
    def categories(
        self,
        info: strawberry.Info
    ) -> list[CategoryType]:

        db: Session = info.context["db"]

        categories = db.query(Category).all()

        return [
            CategoryType(
                id=category.id,
                name=category.name
            )
            for category in categories
        ]


@strawberry.input
class AddExpenseInput:
    amount: float
    description: str
    spent_on: date
    category_id: int


@strawberry.type
class Mutation:

    @strawberry.mutation
    def add_expense(
        self,
        info: strawberry.Info,
        input: AddExpenseInput
    ) -> ExpenseType:

        db: Session = info.context["db"]

        category = db.query(Category).filter(
            Category.id == input.category_id
        ).first()

        if category is None:
            raise ValueError("Category not found")

        new_expense = Expense(
            amount=input.amount,
            description=input.description,
            spent_on=input.spent_on,
            category_id=input.category_id
        )

        db.add(new_expense)
        db.commit()
        db.refresh(new_expense)

        return ExpenseType(
            id=new_expense.id,
            amount=new_expense.amount,
            description=new_expense.description,
            spent_on=new_expense.spent_on,
            category_id=new_expense.category_id,
            category=CategoryType(
                id=category.id,
                name=category.name
            )
        )

    @strawberry.mutation
    def delete_expense(self, info: strawberry.Info, id: int) -> bool:
        db: Session = info.context["db"]

        expense = db.query(Expense).filter(
            Expense.id == id
        ).first()

        if expense is None:
            raise ValueError("Expense not found")

        db.delete(expense)
        db.commit()

        return True


schema = strawberry.Schema(
    query=Query,
    mutation=Mutation
)
