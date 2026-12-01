
from sqlalchemy import create_engine, select, text
from sqlalchemy.orm import Session

from app.models import Category, Expense
from app.database import engine as postgres_engine
import os
# Connect to the original SQLite database
SQLITE_PATH = os.getenv(
    "SQLITE_PATH",
    "expense_tracker.db"
)

sqlite_engine = create_engine(
    f"sqlite:///{SQLITE_PATH}"
)

with Session(sqlite_engine) as source:
    with Session(postgres_engine) as target:

        # Prevent accidental duplicate migration
        if target.scalar(select(Category.id).limit(1)) is not None:
            raise RuntimeError("PostgreSQL already contains categories.")

        # Copy categories first
        categories = source.scalars(select(Category)).all()

        target.add_all([
            Category(id=c.id, name=c.name)
            for c in categories
        ])
        target.flush()

        # Copy expenses, preserving IDs and category IDs
        expenses = source.scalars(select(Expense)).all()

        target.add_all([
            Expense(
                id=e.id,
                amount=e.amount,
                description=e.description,
                spent_on=e.spent_on,
                category_id=e.category_id
            )
            for e in expenses
        ])

        target.commit()

        # Reset PostgreSQL ID sequences
        for table in ("categories", "expenses"):
            target.execute(text(
                f"""
                SELECT setval(
                    pg_get_serial_sequence('{table}', 'id'),
                    COALESCE((SELECT MAX(id) FROM {table}), 1),
                    EXISTS(SELECT 1 FROM {table})
                )
                """
            ))

        target.commit()

print("SQLite to PostgreSQL migration completed!")
