from datetime import date

from app.database import SessionLocal
from app.models import Category, Expense


def seed_data():
    db = SessionLocal()

    try:
        # Create categories
        categories = [
            Category(name="Food"),
            Category(name="Travel"),
            Category(name="Shopping"),
            Category(name="Bills"),
            Category(name="Entertainment"),
        ]

        db.add_all(categories)
        db.commit()

        # Create expenses
        expenses = [
            Expense(amount=200, description="Lunch", spent_on=date(2026, 10, 5), category_id=1),
            Expense(amount=150, description="Breakfast", spent_on=date(2026, 10, 8), category_id=1),
            Expense(amount=500, description="Bus ticket", spent_on=date(2026, 10, 10), category_id=2),
            Expense(amount=1000, description="Clothes", spent_on=date(2026, 10, 15), category_id=3),
            Expense(amount=800, description="Electricity bill", spent_on=date(2026, 10, 20), category_id=4),
            Expense(amount=300, description="Movie", spent_on=date(2026, 10, 25), category_id=5),

            Expense(amount=250, description="Dinner", spent_on=date(2026, 11, 2), category_id=1),
            Expense(amount=400, description="Groceries", spent_on=date(2026, 11, 5), category_id=1),
            Expense(amount=600, description="Train ticket", spent_on=date(2026, 11, 10), category_id=2),
            Expense(amount=1500, description="Shoes", spent_on=date(2026, 11, 15), category_id=3),
            Expense(amount=900, description="Internet bill", spent_on=date(2026, 11, 20), category_id=4),
            Expense(amount=350, description="Concert", spent_on=date(2026, 11, 25), category_id=5),
        ]

        db.add_all(expenses)
        db.commit()

        print("Seed data inserted successfully!")

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


if __name__ == "__main__":
    seed_data()