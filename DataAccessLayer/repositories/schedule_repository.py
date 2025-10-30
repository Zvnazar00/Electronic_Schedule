from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import and_
from .base_repository import BaseRepository
from ..models.db_models import ScheduleEntry


class ScheduleRepository(BaseRepository[ScheduleEntry]):
    def __init__(self):
        super().__init__(ScheduleEntry)
    
    def get_by_teacher(self, session: Session, teacher_id: int) -> List[ScheduleEntry]:
        return session.query(ScheduleEntry).filter(ScheduleEntry.teacher_id == teacher_id).all()
    
    def get_by_group(self, session: Session, group_id: int) -> List[ScheduleEntry]:
        return session.query(ScheduleEntry).filter(ScheduleEntry.group_id == group_id).all()
    
    def get_by_auditorium(self, session: Session, auditorium_id: int) -> List[ScheduleEntry]:
        return session.query(ScheduleEntry).filter(ScheduleEntry.auditorium_id == auditorium_id).all()
    
    def get_by_discipline(self, session: Session, discipline_id: int) -> List[ScheduleEntry]:
        return session.query(ScheduleEntry).filter(ScheduleEntry.discipline_id == discipline_id).all()
    
    def get_by_filters(self, session: Session, teacher_id: Optional[int] = None, 
                      group_id: Optional[int] = None, auditorium_id: Optional[int] = None,
                      discipline_id: Optional[int] = None, day_of_week: Optional[int] = None) -> List[ScheduleEntry]:
        query = session.query(ScheduleEntry)
        
        if teacher_id:
            query = query.filter(ScheduleEntry.teacher_id == teacher_id)
        if group_id:
            query = query.filter(ScheduleEntry.group_id == group_id)
        if auditorium_id:
            query = query.filter(ScheduleEntry.auditorium_id == auditorium_id)
        if discipline_id:
            query = query.filter(ScheduleEntry.discipline_id == discipline_id)
        if day_of_week is not None:
            query = query.filter(ScheduleEntry.day_of_week == day_of_week)
        
        return query.all()
