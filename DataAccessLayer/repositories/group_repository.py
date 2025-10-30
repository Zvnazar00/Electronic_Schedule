from typing import List, Optional
from sqlalchemy.orm import Session
from .base_repository import BaseRepository
from ..models.db_models import Group


class GroupRepository(BaseRepository[Group]):
    def __init__(self):
        super().__init__(Group)
    
    def get_by_name(self, session: Session, name: str) -> Optional[Group]:
        return session.query(Group).filter(Group.name == name).first()
