from pydantic import BaseModel, ConfigDict
from datetime import date
from pydantic import Field



class CategoryCreate(BaseModel):
    name: str


class CategoryResponse(BaseModel):
    id: int
    name: str

    model_config = ConfigDict(from_attributes=True)


class ExpenseCreate(BaseModel):
    amount: float = Field(gt=0)
    description: str
    spent_on: date
    category_id: int


class ExpenseResponse(BaseModel):
    id: int
    amount: float
    description: str
    spent_on: date
    category_id: int
    category: CategoryResponse

    model_config = ConfigDict(from_attributes=True)

class ExpenseUpdate(BaseModel):
    amount: float = Field(gt=0)
    description: str
    spent_on: date
    category_id: int