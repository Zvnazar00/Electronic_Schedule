from dataclasses import dataclass
from typing import Optional
from datetime import time, datetime
from enum import Enum


class UserRole(Enum):
    ADMINISTRATOR = "administrator"
    EDITOR = "editor"
    MANAGEMENT = "management"
    TEACHER = "teacher"
    STUDENT = "student"


@dataclass
class User:
    id: int
    username: str
    email: str
    full_name: str
    role: UserRole
    group_id: Optional[int]
    created_at: datetime
    updated_at: datetime


@dataclass
class Auditorium:
    id: int
    name: str
    capacity: int
    description: Optional[str]
    created_at: datetime
    updated_at: datetime


@dataclass
class Group:
    id: int
    name: str
    description: Optional[str]
    created_at: datetime
    updated_at: datetime


@dataclass
class Teacher:
    id: int
    full_name: str
    email: str
    phone: Optional[str]
    department: Optional[str]
    created_at: datetime
    updated_at: datetime


@dataclass
class Discipline:
    id: int
    name: str
    description: Optional[str]
    credits: Optional[int]
    created_at: datetime
    updated_at: datetime


@dataclass
class ScheduleEntry:
    id: int
    day_of_week: int
    start_time: time
    end_time: time
    week_type: Optional[str]
    teacher_id: int
    group_id: int
    discipline_id: int
    auditorium_id: int
    created_at: datetime
    updated_at: datetime
