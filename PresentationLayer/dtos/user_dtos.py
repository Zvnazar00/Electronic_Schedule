from pydantic import BaseModel, Field, EmailStr
from typing import Optional
from datetime import datetime
from .schedule_dtos import UserRoleDTO


class UserCreateDTO(BaseModel):
    username: str = Field(..., min_length=3, max_length=50, description="Ім'я користувача")
    email: EmailStr = Field(..., description="Email адреса")
    full_name: str = Field(..., min_length=1, max_length=100, description="Повне ім'я")
    role: UserRoleDTO = Field(..., description="Роль користувача")
    group_id: Optional[int] = Field(None, description="ID групи")


class UserUpdateDTO(BaseModel):
    username: Optional[str] = Field(None, min_length=3, max_length=50)
    email: Optional[EmailStr] = None
    full_name: Optional[str] = Field(None, min_length=1, max_length=100)
    role: Optional[UserRoleDTO] = None
    group_id: Optional[int] = None


class UserResponseDTO(BaseModel):
    id: int
    username: str
    email: str
    full_name: str
    role: UserRoleDTO
    group_id: Optional[int]
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
