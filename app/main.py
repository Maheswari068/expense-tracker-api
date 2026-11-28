
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from strawberry.fastapi import GraphQLRouter
from app.database import Base, engine, get_db
from app import models
from app.routes import categories, expenses
from app.routes.expenses import summary_router
from app.graphql.schema import schema
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pathlib import Path

# Create database tables
Base.metadata.create_all(bind=engine)
FRONTEND_DIR = Path(__file__).resolve().parent.parent / "frontend"

# Create FastAPI application
app = FastAPI(title="Expense Tracker API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)
# Provide database session to GraphQL
def get_context(db: Session = Depends(get_db)):
    return {"db": db}


# Configure GraphQL
graphql_app = GraphQLRouter(
    schema,
    context_getter=get_context
)


# Register REST routes
app.include_router(categories.router)
app.include_router(expenses.router)
app.include_router(summary_router)


# Register GraphQL route
app.include_router(
    graphql_app,
    prefix="/graphql"
)

app.mount(
    "/static",
    StaticFiles(directory=FRONTEND_DIR),
    name="static"
)
# Home endpoint
@app.get("/")
def home():
    return FileResponse(FRONTEND_DIR / "index.html")
