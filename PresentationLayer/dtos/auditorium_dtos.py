from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class AuditoriumCreateDTO(BaseModel):
    name: str = Field(..., min_length=1, max_length=50, description="Назва аудиторії")
    capacity: int = Field(..., gt=0, description="Місткість аудиторії")
    description: Optional[str] = Field(None, description="Опис аудиторії")


class AuditoriumUpdateDTO(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=50)
    capacity: Optional[int] = Field(None, gt=0)
    description: Optional[str] = None


class AuditoriumResponseDTO(BaseModel):
    id: int
    name: str
    capacity: int
    description: Optional[str]
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
