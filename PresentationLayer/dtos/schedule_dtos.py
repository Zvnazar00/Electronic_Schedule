from pydantic import BaseModel, Field
from typing import Optional
from datetime import time
from enum import Enum


class UserRoleDTO(str, Enum):
    ADMINISTRATOR = "administrator"
    EDITOR = "editor"
    MANAGEMENT = "management"
    TEACHER = "teacher"
    STUDENT = "student"


class ScheduleEntryCreateDTO(BaseModel):
    day_of_week: int = Field(..., ge=0, le=6, description="День тижня (0-6, понеділок-неділя)")
    start_time: time = Field(..., description="Час початку")
    end_time: time = Field(..., description="Час закінчення")
    week_type: Optional[str] = Field(None, description="Тип тижня (odd, even, both)")
    teacher_id: int = Field(..., description="ID викладача")
    group_id: int = Field(..., description="ID групи")
    discipline_id: int = Field(..., description="ID дисципліни")
    auditorium_id: int = Field(..., description="ID аудиторії")


class ScheduleEntryUpdateDTO(BaseModel):
    day_of_week: Optional[int] = Field(None, ge=0, le=6)
    start_time: Optional[time] = None
    end_time: Optional[time] = None
    week_type: Optional[str] = None
    teacher_id: Optional[int] = None
    group_id: Optional[int] = None
    discipline_id: Optional[int] = None
    auditorium_id: Optional[int] = None


class ScheduleEntryResponseDTO(BaseModel):
    id: int
    day_of_week: int
    start_time: time
    end_time: time
    week_type: Optional[str]
    teacher_id: int
    group_id: int
    discipline_id: int
    auditorium_id: int
    
    class Config:
        from_attributes = True


class ScheduleFilterDTO(BaseModel):
    teacher_id: Optional[int] = None
    group_id: Optional[int] = None
    auditorium_id: Optional[int] = None
    discipline_id: Optional[int] = None
    day_of_week: Optional[int] = Field(None, ge=0, le=6)
