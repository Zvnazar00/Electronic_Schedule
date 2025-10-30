from typing import List, Optional
from sqlalchemy.orm import Session
from DataAccessLayer.unit_of_work import IUnitOfWork
from BusinessLogicLayer.models.business_models import User, UserRole
from BusinessLogicLayer.exceptions.business_exceptions import (
    EntityNotFoundError, 
    InsufficientPermissionsError,
    ValidationError,
    ConflictError
)


class UserService:
    def __init__(self, unit_of_work: IUnitOfWork):
        self._uow = unit_of_work
    
    def _check_permissions(self, user: User, action: str) -> None:
        if action == "manage_users":
            if user.role not in [UserRole.ADMINISTRATOR, UserRole.EDITOR]:
                raise InsufficientPermissionsError("editor або administrator")
        elif action == "view_users":
            if user.role not in [UserRole.ADMINISTRATOR, UserRole.EDITOR, UserRole.MANAGEMENT]:
                raise InsufficientPermissionsError("management, editor або administrator")
    
    def _validate_user_data(self, user_data: dict) -> None:
        if user_data.get('username'):
            if len(user_data['username']) < 3:
                raise ValidationError("username", "Ім'я користувача повинно містити мінімум 3 символи")
        
        if user_data.get('email'):
            if '@' not in user_data['email']:
                raise ValidationError("email", "Невірний формат email")
        
        if user_data.get('full_name'):
            if len(user_data['full_name']) < 1:
                raise ValidationError("full_name", "Повне ім'я не може бути порожнім")
    
    def get_user_by_id(self, user: User, user_id: int) -> User:
        self._check_permissions(user, "view_users")
        
        with self._uow as uow:
            db_user = uow.users.get_by_id(uow._session, user_id)
            if not db_user:
                raise EntityNotFoundError("Користувач", user_id)
            
            return self._map_to_business_model(db_user)
    
    def get_all_users(self, user: User, skip: int = 0, limit: int = 100) -> List[User]:
        self._check_permissions(user, "view_users")
        
        with self._uow as uow:
            db_users = uow.users.get_all(uow._session, skip, limit)
            return [self._map_to_business_model(db_user) for db_user in db_users]
    
    def get_users_by_role(self, user: User, role: UserRole) -> List[User]:
        self._check_permissions(user, "view_users")
        
        with self._uow as uow:
            db_users = uow.users.get_by_role(uow._session, role)
            return [self._map_to_business_model(db_user) for db_user in db_users]
    
    def create_user(self, user: User, user_data: dict) -> User:
        self._check_permissions(user, "manage_users")
        self._validate_user_data(user_data)
        
        with self._uow as uow:
            self._check_username_unique(uow, user_data.get('username'))
            self._check_email_unique(uow, user_data.get('email'))
            
            db_user = uow.users.create(uow._session, user_data)
            return self._map_to_business_model(db_user)
    
    def update_user(self, user: User, user_id: int, update_data: dict) -> User:
        self._check_permissions(user, "manage_users")
        self._validate_user_data(update_data)
        
        with self._uow as uow:
            existing_user = uow.users.get_by_id(uow._session, user_id)
            if not existing_user:
                raise EntityNotFoundError("Користувач", user_id)
            
            if update_data.get('username') and update_data['username'] != existing_user.username:
                self._check_username_unique(uow, update_data['username'])
            
            if update_data.get('email') and update_data['email'] != existing_user.email:
                self._check_email_unique(uow, update_data['email'])
            
            updated_user = uow.users.update(uow._session, user_id, update_data)
            return self._map_to_business_model(updated_user)
    
    def delete_user(self, user: User, user_id: int) -> bool:
        self._check_permissions(user, "manage_users")
        
        with self._uow as uow:
            return uow.users.delete(uow._session, user_id)
    
    def get_teacher_load(self, user: User, teacher_id: int) -> dict:
        self._check_permissions(user, "view_users")
        
        with self._uow as uow:
            teacher = uow.teachers.get_by_id(uow._session, teacher_id)
            if not teacher:
                raise EntityNotFoundError("Викладач", teacher_id)
            
            schedules = uow.schedules.get_by_teacher(uow._session, teacher_id)
            
            total_hours = 0
            disciplines_count = set()
            groups_count = set()
            
            for schedule in schedules:
                start_hour = schedule.start_time.hour
                end_hour = schedule.end_time.hour
                total_hours += end_hour - start_hour
                disciplines_count.add(schedule.discipline_id)
                groups_count.add(schedule.group_id)
            
            return {
                "teacher_id": teacher_id,
                "teacher_name": teacher.full_name,
                "total_hours": total_hours,
                "disciplines_count": len(disciplines_count),
                "groups_count": len(groups_count),
                "schedules_count": len(schedules)
            }
    
    def _check_username_unique(self, uow, username: str) -> None:
        if username and uow.users.get_by_username(uow._session, username):
            raise ConflictError(f"Користувач з іменем '{username}' вже існує")
    
    def _check_email_unique(self, uow, email: str) -> None:
        if email and uow.users.get_by_email(uow._session, email):
            raise ConflictError(f"Користувач з email '{email}' вже існує")
    
    def _map_to_business_model(self, db_user) -> User:
        return User(
            id=db_user.id,
            username=db_user.username,
            email=db_user.email,
            full_name=db_user.full_name,
            role=UserRole(db_user.role.value),
            group_id=db_user.group_id,
            created_at=db_user.created_at,
            updated_at=db_user.updated_at
        )
