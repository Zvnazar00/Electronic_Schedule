import pytest
from unittest.mock import Mock, patch
from datetime import time
from BusinessLogicLayer.services.schedule_service import ScheduleService
from BusinessLogicLayer.models.business_models import User, UserRole, ScheduleEntry
from BusinessLogicLayer.exceptions.business_exceptions import (
    InsufficientPermissionsError,
    EntityNotFoundError,
    ValidationError,
    ConflictError
)


class TestScheduleService:
    
    def test_get_schedule_entries_admin_success(self, mock_user, mock_unit_of_work):
        mock_user.role = UserRole.ADMINISTRATOR
        mock_schedule_entry = Mock()
        mock_schedule_entry.id = 1
        mock_schedule_entry.day_of_week = 1
        mock_schedule_entry.start_time = time(9, 0)
        mock_schedule_entry.end_time = time(10, 30)
        mock_schedule_entry.week_type = "odd"
        mock_schedule_entry.teacher_id = 1
        mock_schedule_entry.group_id = 1
        mock_schedule_entry.discipline_id = 1
        mock_schedule_entry.auditorium_id = 1
        mock_schedule_entry.created_at = None
        mock_schedule_entry.updated_at = None
        
        mock_unit_of_work.schedules.get_all.return_value = [mock_schedule_entry]
        
        service = ScheduleService(mock_unit_of_work)
        result = service.get_schedule_entries(mock_user)
        
        assert len(result) == 1
        assert result[0].id == 1
        assert result[0].day_of_week == 1
        mock_unit_of_work.schedules.get_all.assert_called_once()
    
    def test_get_schedule_entries_student_insufficient_permissions(self, mock_student_user, mock_unit_of_work):
        mock_student_user.role = UserRole.STUDENT
        
        service = ScheduleService(mock_unit_of_work)
        
        with pytest.raises(InsufficientPermissionsError) as exc_info:
            service.get_schedule_entries(mock_student_user)
        
        assert "management, editor або administrator" in str(exc_info.value)
    
    def test_get_teacher_schedule_teacher_own_schedule(self, mock_teacher_user, mock_unit_of_work):
        mock_schedule_entry = Mock()
        mock_schedule_entry.id = 1
        mock_schedule_entry.day_of_week = 1
        mock_schedule_entry.start_time = time(9, 0)
        mock_schedule_entry.end_time = time(10, 30)
        mock_schedule_entry.week_type = "odd"
        mock_schedule_entry.teacher_id = 2
        mock_schedule_entry.group_id = 1
        mock_schedule_entry.discipline_id = 1
        mock_schedule_entry.auditorium_id = 1
        mock_schedule_entry.created_at = None
        mock_schedule_entry.updated_at = None
        
        mock_unit_of_work.schedules.get_by_teacher.return_value = [mock_schedule_entry]
        
        service = ScheduleService(mock_unit_of_work)
        result = service.get_teacher_schedule(mock_teacher_user, 2)
        
        assert len(result) == 1
        assert result[0].teacher_id == 2
        mock_unit_of_work.schedules.get_by_teacher.assert_called_once_with(mock_unit_of_work._session, 2)
    
    def test_get_teacher_schedule_teacher_other_teacher_insufficient_permissions(self, mock_teacher_user, mock_unit_of_work):
        mock_teacher_user.role = UserRole.TEACHER
        mock_teacher_user.id = 2
        
        service = ScheduleService(mock_unit_of_work)
        
        with pytest.raises(InsufficientPermissionsError) as exc_info:
            service.get_teacher_schedule(mock_teacher_user, 3)
        
        assert "teacher (тільки свій розклад)" in str(exc_info.value)
    
    def test_create_schedule_entry_validation_error(self, mock_user, mock_unit_of_work):
        mock_user.role = UserRole.ADMINISTRATOR
        
        service = ScheduleService(mock_unit_of_work)
        
        invalid_data = {
            "day_of_week": 1,
            "start_time": time(10, 0),
            "end_time": time(9, 0),
            "teacher_id": 1,
            "group_id": 1,
            "discipline_id": 1,
            "auditorium_id": 1
        }
        
        with pytest.raises(ValidationError) as exc_info:
            service.create_schedule_entry(mock_user, invalid_data)
        
        assert "end_time" in str(exc_info.value)
        assert "пізніше часу початку" in str(exc_info.value)
    
    def test_create_schedule_entry_entity_not_found(self, mock_user, mock_unit_of_work):
        mock_user.role = UserRole.ADMINISTRATOR
        
        mock_unit_of_work.teachers.get_by_id.return_value = None
        
        service = ScheduleService(mock_unit_of_work)
        
        valid_data = {
            "day_of_week": 1,
            "start_time": time(9, 0),
            "end_time": time(10, 30),
            "teacher_id": 999,
            "group_id": 1,
            "discipline_id": 1,
            "auditorium_id": 1
        }
        
        with pytest.raises(EntityNotFoundError) as exc_info:
            service.create_schedule_entry(mock_user, valid_data)
        
        assert "Викладач" in str(exc_info.value)
        assert "999" in str(exc_info.value)
    
    def test_create_schedule_entry_success(self, mock_user, mock_unit_of_work):
        mock_user.role = UserRole.ADMINISTRATOR
        
        mock_teacher = Mock()
        mock_group = Mock()
        mock_discipline = Mock()
        mock_auditorium = Mock()
        
        mock_unit_of_work.teachers.get_by_id.return_value = mock_teacher
        mock_unit_of_work.groups.get_by_id.return_value = mock_group
        mock_unit_of_work.disciplines.get_by_id.return_value = mock_discipline
        mock_unit_of_work.auditoriums.get_by_id.return_value = mock_auditorium
        mock_unit_of_work.schedules.get_by_filters.return_value = []
        
        mock_created_entry = Mock()
        mock_created_entry.id = 1
        mock_created_entry.day_of_week = 1
        mock_created_entry.start_time = time(9, 0)
        mock_created_entry.end_time = time(10, 30)
        mock_created_entry.week_type = "odd"
        mock_created_entry.teacher_id = 1
        mock_created_entry.group_id = 1
        mock_created_entry.discipline_id = 1
        mock_created_entry.auditorium_id = 1
        mock_created_entry.created_at = None
        mock_created_entry.updated_at = None
        
        mock_unit_of_work.schedules.create.return_value = mock_created_entry
        
        service = ScheduleService(mock_unit_of_work)
        
        valid_data = {
            "day_of_week": 1,
            "start_time": time(9, 0),
            "end_time": time(10, 30),
            "teacher_id": 1,
            "group_id": 1,
            "discipline_id": 1,
            "auditorium_id": 1
        }
        
        result = service.create_schedule_entry(mock_user, valid_data)
        
        assert result.id == 1
        assert result.day_of_week == 1
        mock_unit_of_work.schedules.create.assert_called_once()
    
    def test_delete_schedule_entry_success(self, mock_user, mock_unit_of_work):
        mock_user.role = UserRole.ADMINISTRATOR
        
        mock_unit_of_work.schedules.delete.return_value = True
        
        service = ScheduleService(mock_unit_of_work)
        result = service.delete_schedule_entry(mock_user, 1)
        
        assert result is True
        mock_unit_of_work.schedules.delete.assert_called_once_with(mock_unit_of_work._session, 1)
    
    def test_delete_schedule_entry_not_found(self, mock_user, mock_unit_of_work):
        mock_user.role = UserRole.ADMINISTRATOR
        
        mock_unit_of_work.schedules.delete.return_value = False
        
        service = ScheduleService(mock_unit_of_work)
        result = service.delete_schedule_entry(mock_user, 999)
        
        assert result is False
