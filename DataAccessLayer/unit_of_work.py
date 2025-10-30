from abc import ABC, abstractmethod
from sqlalchemy.orm import Session
from .repositories.auditorium_repository import AuditoriumRepository
from .repositories.group_repository import GroupRepository
from .repositories.teacher_repository import TeacherRepository
from .repositories.discipline_repository import DisciplineRepository
from .repositories.schedule_repository import ScheduleRepository
from .repositories.user_repository import UserRepository


class IUnitOfWork(ABC):
    @abstractmethod
    def __enter__(self):
        pass
    
    @abstractmethod
    def __exit__(self, exc_type, exc_val, exc_tb):
        pass
    
    @property
    @abstractmethod
    def auditoriums(self) -> AuditoriumRepository:
        pass
    
    @property
    @abstractmethod
    def groups(self) -> GroupRepository:
        pass
    
    @property
    @abstractmethod
    def teachers(self) -> TeacherRepository:
        pass
    
    @property
    @abstractmethod
    def disciplines(self) -> DisciplineRepository:
        pass
    
    @property
    @abstractmethod
    def schedules(self) -> ScheduleRepository:
        pass
    
    @property
    @abstractmethod
    def users(self) -> UserRepository:
        pass
    
    @abstractmethod
    def commit(self):
        pass
    
    @abstractmethod
    def rollback(self):
        pass


class UnitOfWork(IUnitOfWork):
    def __init__(self, session: Session):
        self._session = session
        self._auditoriums = AuditoriumRepository()
        self._groups = GroupRepository()
        self._teachers = TeacherRepository()
        self._disciplines = DisciplineRepository()
        self._schedules = ScheduleRepository()
        self._users = UserRepository()
    
    def __enter__(self):
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type:
            self.rollback()
        else:
            self.commit()
    
    @property
    def auditoriums(self) -> AuditoriumRepository:
        return self._auditoriums
    
    @property
    def groups(self) -> GroupRepository:
        return self._groups
    
    @property
    def teachers(self) -> TeacherRepository:
        return self._teachers
    
    @property
    def disciplines(self) -> DisciplineRepository:
        return self._disciplines
    
    @property
    def schedules(self) -> ScheduleRepository:
        return self._schedules
    
    @property
    def users(self) -> UserRepository:
        return self._users
    
    def commit(self):
        self._session.commit()
    
    def rollback(self):
        self._session.rollback()
