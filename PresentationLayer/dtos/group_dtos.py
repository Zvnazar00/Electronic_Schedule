from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class GroupCreateDTO(BaseModel):
    name: str = Field(..., min_length=1, max_length=50, description="Назва групи")
    description: Optional[str] = Field(None, description="Опис групи")


class GroupUpdateDTO(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=50)
    description: Optional[str] = None


class GroupResponseDTO(BaseModel):
    id: int
    name: str
    description: Optional[str]
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
