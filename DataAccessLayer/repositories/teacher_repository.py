from typing import List, Optional
from sqlalchemy.orm import Session
from .base_repository import BaseRepository
from ..models.db_models import Teacher


class TeacherRepository(BaseRepository[Teacher]):
    def __init__(self):
        super().__init__(Teacher)
    
    def get_by_email(self, session: Session, email: str) -> Optional[Teacher]:
        return session.query(Teacher).filter(Teacher.email == email).first()
    
    def get_by_department(self, session: Session, department: str) -> List[Teacher]:
        return session.query(Teacher).filter(Teacher.department == department).all()
