from pydantic import BaseModel
from datetime import date
from typing import Optional

# Pydantic Structure for the Record Creation
class RecordCreate(BaseModel):
    amount: float
    type: str
    category: str
    description: str
    date: date

# Pydantic Structure for the Record Update
class RecordUpdate(BaseModel):
    amount: Optional[float] = None
    type: Optional[str] = None
    category: Optional[str] = None
    description: Optional[str] = None
    date: Optional[date] = None
