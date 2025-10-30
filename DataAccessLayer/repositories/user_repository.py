from typing import List, Optional
from sqlalchemy.orm import Session
from .base_repository import BaseRepository
from ..models.db_models import User, UserRole


class UserRepository(BaseRepository[User]):
    def __init__(self):
        super().__init__(User)
    
    def get_by_username(self, session: Session, username: str) -> Optional[User]:
        return session.query(User).filter(User.username == username).first()
    
    def get_by_email(self, session: Session, email: str) -> Optional[User]:
        return session.query(User).filter(User.email == email).first()
    
    def get_by_role(self, session: Session, role: UserRole) -> List[User]:
        return session.query(User).filter(User.role == role).all()
    
    def get_teachers(self, session: Session) -> List[User]:
        return session.query(User).filter(User.role == UserRole.TEACHER).all()
    
    def get_students(self, session: Session) -> List[User]:
        return session.query(User).filter(User.role == UserRole.STUDENT).all()
    
    def create(self, session: Session, user_data: dict) -> User:
        # Преобразуем строковую роль в enum
        if 'role' in user_data and isinstance(user_data['role'], str):
            user_data['role'] = UserRole(user_data['role'])
        
        db_user = User(**user_data)
        session.add(db_user)
        session.commit()
        session.refresh(db_user)
        return db_user