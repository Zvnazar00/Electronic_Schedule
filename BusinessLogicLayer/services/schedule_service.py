from typing import List, Optional
from sqlalchemy.orm import Session
from DataAccessLayer.unit_of_work import IUnitOfWork
from BusinessLogicLayer.models.business_models import ScheduleEntry, User, UserRole
from BusinessLogicLayer.exceptions.business_exceptions import (
    EntityNotFoundError, 
    InsufficientPermissionsError,
    ValidationError,
    ConflictError
)


class ScheduleService:
    def __init__(self, unit_of_work: IUnitOfWork):
        self._uow = unit_of_work
    
    def _check_permissions(self, user: User, action: str) -> None:
        if action == "view_all":
            if user.role not in [UserRole.ADMINISTRATOR, UserRole.EDITOR, UserRole.MANAGEMENT]:
                raise InsufficientPermissionsError("management, editor або administrator")
        elif action == "create_edit":
            if user.role not in [UserRole.ADMINISTRATOR, UserRole.EDITOR]:
                raise InsufficientPermissionsError("editor або administrator")
        elif action == "view_own":
            if user.role not in [UserRole.TEACHER, UserRole.STUDENT, UserRole.ADMINISTRATOR, UserRole.EDITOR, UserRole.MANAGEMENT]:
                raise InsufficientPermissionsError("teacher, student, management, editor або administrator")
    
    def _validate_schedule_entry(self, schedule_data: dict) -> None:
        if schedule_data.get('start_time') and schedule_data.get('end_time'):
            if schedule_data['start_time'] >= schedule_data['end_time']:
                raise ValidationError("end_time", "Час закінчення повинен бути пізніше часу початку")
        
        if schedule_data.get('day_of_week') is not None:
            if not 0 <= schedule_data['day_of_week'] <= 6:
                raise ValidationError("day_of_week", "День тижня повинен бути від 0 до 6")
    
    def get_schedule_entries(self, user: User, filters: Optional[dict] = None) -> List[ScheduleEntry]:
        self._check_permissions(user, "view_all")
        
        with self._uow as uow:
            if filters:
                entries = uow.schedules.get_by_filters(
                    uow._session,
                    teacher_id=filters.get('teacher_id'),
                    group_id=filters.get('group_id'),
                    auditorium_id=filters.get('auditorium_id'),
                    discipline_id=filters.get('discipline_id'),
                    day_of_week=filters.get('day_of_week')
                )
            else:
                entries = uow.schedules.get_all(uow._session)
            
            return [self._map_to_business_model(entry) for entry in entries]
    
    def get_teacher_schedule(self, user: User, teacher_id: int) -> List[ScheduleEntry]:
        self._check_permissions(user, "view_own")
        
        if user.role == UserRole.TEACHER and user.id != teacher_id:
            raise InsufficientPermissionsError("teacher (тільки свій розклад)")
        
        with self._uow as uow:
            entries = uow.schedules.get_by_teacher(uow._session, teacher_id)
            return [self._map_to_business_model(entry) for entry in entries]
    
    def get_group_schedule(self, user: User, group_id: int) -> List[ScheduleEntry]:
        self._check_permissions(user, "view_own")
        
        with self._uow as uow:
            entries = uow.schedules.get_by_group(uow._session, group_id)
            return [self._map_to_business_model(entry) for entry in entries]
    
    def create_schedule_entry(self, user: User, schedule_data: dict) -> ScheduleEntry:
        self._check_permissions(user, "create_edit")
        self._validate_schedule_entry(schedule_data)
        
        with self._uow as uow:
            self._check_entity_exists(uow, schedule_data)
            self._check_schedule_conflict(uow, schedule_data)
            
            db_entry = uow.schedules.create(uow._session, schedule_data)
            return self._map_to_business_model(db_entry)
    
    def update_schedule_entry(self, user: User, entry_id: int, update_data: dict) -> ScheduleEntry:
        self._check_permissions(user, "create_edit")
        self._validate_schedule_entry(update_data)
        
        with self._uow as uow:
            existing_entry = uow.schedules.get_by_id(uow._session, entry_id)
            if not existing_entry:
                raise EntityNotFoundError("Запис розкладу", entry_id)
            
            self._check_entity_exists(uow, update_data)
            self._check_schedule_conflict(uow, update_data, exclude_id=entry_id)
            
            updated_entry = uow.schedules.update(uow._session, entry_id, update_data)
            return self._map_to_business_model(updated_entry)
    
    def delete_schedule_entry(self, user: User, entry_id: int) -> bool:
        self._check_permissions(user, "create_edit")
        
        with self._uow as uow:
            return uow.schedules.delete(uow._session, entry_id)
    
    def _check_entity_exists(self, uow, data: dict) -> None:
        if data.get('teacher_id'):
            if not uow.teachers.get_by_id(uow._session, data['teacher_id']):
                raise EntityNotFoundError("Викладач", data['teacher_id'])
        
        if data.get('group_id'):
            if not uow.groups.get_by_id(uow._session, data['group_id']):
                raise EntityNotFoundError("Група", data['group_id'])
        
        if data.get('discipline_id'):
            if not uow.disciplines.get_by_id(uow._session, data['discipline_id']):
                raise EntityNotFoundError("Дисципліна", data['discipline_id'])
        
        if data.get('auditorium_id'):
            if not uow.auditoriums.get_by_id(uow._session, data['auditorium_id']):
                raise EntityNotFoundError("Аудиторія", data['auditorium_id'])
    
    def _check_schedule_conflict(self, uow, data: dict, exclude_id: Optional[int] = None) -> None:
        if not all(key in data for key in ['day_of_week', 'start_time', 'end_time', 'auditorium_id']):
            return
        
        existing_entries = uow.schedules.get_by_filters(
            uow._session,
            auditorium_id=data['auditorium_id'],
            day_of_week=data['day_of_week']
        )
        
        for entry in existing_entries:
            if exclude_id and entry.id == exclude_id:
                continue
            
            if (entry.start_time < data['end_time'] and entry.end_time > data['start_time']):
                raise ConflictError(f"Аудиторія {data['auditorium_id']} зайнята в цей час")
    
    def _map_to_business_model(self, db_entry) -> ScheduleEntry:
        return ScheduleEntry(
            id=db_entry.id,
            day_of_week=db_entry.day_of_week,
            start_time=db_entry.start_time,
            end_time=db_entry.end_time,
            week_type=db_entry.week_type,
            teacher_id=db_entry.teacher_id,
            group_id=db_entry.group_id,
            discipline_id=db_entry.discipline_id,
            auditorium_id=db_entry.auditorium_id,
            created_at=db_entry.created_at,
            updated_at=db_entry.updated_at
        )
