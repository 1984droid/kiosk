# app/schemas/meta.py

from typing import Optional
from pydantic import BaseModel


class Branch(BaseModel):
    id: str
    name: str

class StatusCode(BaseModel):
    code: int
    label: str

class Employee(BaseModel):
    id: str
    name: Optional[str] = None
    inactive: Optional[bool] = None
    dept: Optional[str] = None
    branch_id: Optional[str] = None
