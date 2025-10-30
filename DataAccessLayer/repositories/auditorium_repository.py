from typing import List, Optional
from sqlalchemy.orm import Session
from .base_repository import BaseRepository
from ..models.db_models import Auditorium


class AuditoriumRepository(BaseRepository[Auditorium]):
    def __init__(self):
        super().__init__(Auditorium)
    
    def get_by_name(self, session: Session, name: str) -> Optional[Auditorium]:
        return session.query(Auditorium).filter(Auditorium.name == name).first()
    
    def get_by_capacity(self, session: Session, min_capacity: int) -> List[Auditorium]:
        return session.query(Auditorium).filter(Auditorium.capacity >= min_capacity).all()
