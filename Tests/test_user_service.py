import pytest
from unittest.mock import Mock, patch
from BusinessLogicLayer.services.user_service import UserService
from BusinessLogicLayer.models.business_models import User, UserRole
from BusinessLogicLayer.exceptions.business_exceptions import (
    InsufficientPermissionsError,
    EntityNotFoundError,
    ValidationError,
    ConflictError
)


class TestUserService:
    
    def test_get_all_users_admin_success(self, mock_user, mock_unit_of_work):
        mock_user.role = UserRole.ADMINISTRATOR
        
        mock_db_user = Mock()
        mock_db_user.id = 1
        mock_db_user.username = "test"
        mock_db_user.email = "test@example.com"
        mock_db_user.full_name = "Test User"
        mock_db_user.role = Mock()
        mock_db_user.role.value = "administrator"
        mock_db_user.created_at = None
        mock_db_user.updated_at = None
        
        mock_unit_of_work.users.get_all.return_value = [mock_db_user]
        
        service = UserService(mock_unit_of_work)
        result = service.get_all_users(mock_user, 0, 10)
        
        assert len(result) == 1
        assert result[0].id == 1
        assert result[0].username == "test"
        mock_unit_of_work.users.get_all.assert_called_once_with(mock_unit_of_work._session, 0, 10)
    
    def test_get_all_users_student_insufficient_permissions(self, mock_student_user, mock_unit_of_work):
        mock_student_user.role = UserRole.STUDENT
        
        service = UserService(mock_unit_of_work)
        
        with pytest.raises(InsufficientPermissionsError) as exc_info:
            service.get_all_users(mock_student_user)
        
        assert "management, editor або administrator" in str(exc_info.value)
    
    def test_get_user_by_id_success(self, mock_user, mock_unit_of_work):
        mock_user.role = UserRole.ADMINISTRATOR
        
        mock_db_user = Mock()
        mock_db_user.id = 1
        mock_db_user.username = "test"
        mock_db_user.email = "test@example.com"
        mock_db_user.full_name = "Test User"
        mock_db_user.role = Mock()
        mock_db_user.role.value = "administrator"
        mock_db_user.created_at = None
        mock_db_user.updated_at = None
        
        mock_unit_of_work.users.get_by_id.return_value = mock_db_user
        
        service = UserService(mock_unit_of_work)
        result = service.get_user_by_id(mock_user, 1)
        
        assert result.id == 1
        assert result.username == "test"
        mock_unit_of_work.users.get_by_id.assert_called_once_with(mock_unit_of_work._session, 1)
    
    def test_get_user_by_id_not_found(self, mock_user, mock_unit_of_work):
        mock_user.role = UserRole.ADMINISTRATOR
        
        mock_unit_of_work.users.get_by_id.return_value = None
        
        service = UserService(mock_unit_of_work)
        
        with pytest.raises(EntityNotFoundError) as exc_info:
            service.get_user_by_id(mock_user, 999)
        
        assert "Користувач" in str(exc_info.value)
        assert "999" in str(exc_info.value)
    
    def test_create_user_validation_error_short_username(self, mock_user, mock_unit_of_work):
        mock_user.role = UserRole.ADMINISTRATOR
        
        service = UserService(mock_unit_of_work)
        
        invalid_data = {
            "username": "ab",
            "email": "test@example.com",
            "full_name": "Test User",
            "role": "administrator"
        }
        
        with pytest.raises(ValidationError) as exc_info:
            service.create_user(mock_user, invalid_data)
        
        assert "username" in str(exc_info.value)
        assert "мінімум 3 символи" in str(exc_info.value)
    
    def test_create_user_validation_error_invalid_email(self, mock_user, mock_unit_of_work):
        mock_user.role = UserRole.ADMINISTRATOR
        
        service = UserService(mock_unit_of_work)
        
        invalid_data = {
            "username": "testuser",
            "email": "invalid-email",
            "full_name": "Test User",
            "role": "administrator"
        }
        
        with pytest.raises(ValidationError) as exc_info:
            service.create_user(mock_user, invalid_data)
        
        assert "email" in str(exc_info.value)
        assert "Невірний формат email" in str(exc_info.value)
    
    def test_create_user_conflict_username_exists(self, mock_user, mock_unit_of_work):
        mock_user.role = UserRole.ADMINISTRATOR
        
        mock_unit_of_work.users.get_by_username.return_value = Mock()
        
        service = UserService(mock_unit_of_work)
        
        user_data = {
            "username": "existing_user",
            "email": "test@example.com",
            "full_name": "Test User",
            "role": "administrator"
        }
        
        with pytest.raises(ConflictError) as exc_info:
            service.create_user(mock_user, user_data)
        
        assert "existing_user" in str(exc_info.value)
        assert "вже існує" in str(exc_info.value)
    
    def test_create_user_success(self, mock_user, mock_unit_of_work):
        mock_user.role = UserRole.ADMINISTRATOR
        
        mock_unit_of_work.users.get_by_username.return_value = None
        mock_unit_of_work.users.get_by_email.return_value = None
        
        mock_created_user = Mock()
        mock_created_user.id = 1
        mock_created_user.username = "newuser"
        mock_created_user.email = "new@example.com"
        mock_created_user.full_name = "New User"
        mock_created_user.role = Mock()
        mock_created_user.role.value = "administrator"
        mock_created_user.created_at = None
        mock_created_user.updated_at = None
        
        mock_unit_of_work.users.create.return_value = mock_created_user
        
        service = UserService(mock_unit_of_work)
        
        user_data = {
            "username": "newuser",
            "email": "new@example.com",
            "full_name": "New User",
            "role": "administrator"
        }
        
        result = service.create_user(mock_user, user_data)
        
        assert result.id == 1
        assert result.username == "newuser"
        mock_unit_of_work.users.create.assert_called_once()
    
    def test_get_teacher_load_success(self, mock_user, mock_unit_of_work):
        mock_user.role = UserRole.ADMINISTRATOR
        
        mock_teacher = Mock()
        mock_teacher.id = 1
        mock_teacher.full_name = "Test Teacher"
        
        mock_schedule = Mock()
        mock_schedule.start_time.hour = 9
        mock_schedule.end_time.hour = 11
        mock_schedule.discipline_id = 1
        mock_schedule.group_id = 1
        
        mock_unit_of_work.teachers.get_by_id.return_value = mock_teacher
        mock_unit_of_work.schedules.get_by_teacher.return_value = [mock_schedule]
        
        service = UserService(mock_unit_of_work)
        result = service.get_teacher_load(mock_user, 1)
        
        assert result["teacher_id"] == 1
        assert result["teacher_name"] == "Test Teacher"
        assert result["total_hours"] == 2
        assert result["disciplines_count"] == 1
        assert result["groups_count"] == 1
        assert result["schedules_count"] == 1
    
    def test_delete_user_success(self, mock_user, mock_unit_of_work):
        mock_user.role = UserRole.ADMINISTRATOR
        
        mock_unit_of_work.users.delete.return_value = True
        
        service = UserService(mock_unit_of_work)
        result = service.delete_user(mock_user, 1)
        
        assert result is True
        mock_unit_of_work.users.delete.assert_called_once_with(mock_unit_of_work._session, 1)
    
    def test_delete_user_not_found(self, mock_user, mock_unit_of_work):
        mock_user.role = UserRole.ADMINISTRATOR
        
        mock_unit_of_work.users.delete.return_value = False
        
        service = UserService(mock_unit_of_work)
        result = service.delete_user(mock_user, 999)
        
        assert result is False
