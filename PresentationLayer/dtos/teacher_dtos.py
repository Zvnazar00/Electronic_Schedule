from pydantic import BaseModel, Field, EmailStr
from typing import Optional
from datetime import datetime


class TeacherCreateDTO(BaseModel):
    full_name: str = Field(..., min_length=1, max_length=100, description="Повне ім'я викладача")
    email: EmailStr = Field(..., description="Email адреса")
    phone: Optional[str] = Field(None, max_length=20, description="Номер телефону")
    department: Optional[str] = Field(None, max_length=100, description="Кафедра")


class TeacherUpdateDTO(BaseModel):
    full_name: Optional[str] = Field(None, min_length=1, max_length=100)
    email: Optional[EmailStr] = None
    phone: Optional[str] = Field(None, max_length=20)
    department: Optional[str] = Field(None, max_length=100)


class TeacherResponseDTO(BaseModel):
    id: int
    full_name: str
    email: str
    phone: Optional[str]
    department: Optional[str]
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
