from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class DisciplineCreateDTO(BaseModel):
    name: str = Field(..., min_length=1, max_length=100, description="Назва дисципліни")
    description: Optional[str] = Field(None, description="Опис дисципліни")
    credits: Optional[int] = Field(None, ge=0, description="Кількість кредитів")


class DisciplineUpdateDTO(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = None
    credits: Optional[int] = Field(None, ge=0)


class DisciplineResponseDTO(BaseModel):
    id: int
    name: str
    description: Optional[str]
    credits: Optional[int]
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
