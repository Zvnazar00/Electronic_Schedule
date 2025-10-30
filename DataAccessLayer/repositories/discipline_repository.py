from typing import List, Optional
from sqlalchemy.orm import Session
from .base_repository import BaseRepository
from ..models.db_models import Discipline


class DisciplineRepository(BaseRepository[Discipline]):
    def __init__(self):
        super().__init__(Discipline)
    
    def get_by_name(self, session: Session, name: str) -> Optional[Discipline]:
        return session.query(Discipline).filter(Discipline.name == name).first()
