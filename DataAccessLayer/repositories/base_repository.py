from abc import ABC, abstractmethod
from typing import Generic, TypeVar, List, Optional, Any
from sqlalchemy.orm import Session

T = TypeVar('T')


class IRepository(ABC, Generic[T]):
    @abstractmethod
    def get_by_id(self, session: Session, id: int) -> Optional[T]:
        pass
    
    @abstractmethod
    def get_all(self, session: Session, skip: int = 0, limit: int = 100) -> List[T]:
        pass
    
    @abstractmethod
    def create(self, session: Session, obj_in: T) -> T:
        pass
    
    @abstractmethod
    def update(self, session: Session, id: int, obj_in: dict) -> Optional[T]:
        pass
    
    @abstractmethod
    def delete(self, session: Session, id: int) -> bool:
        pass


class BaseRepository(IRepository[T]):
    def __init__(self, model_class):
        self.model_class = model_class
    
    def get_by_id(self, session: Session, id: int) -> Optional[T]:
        return session.query(self.model_class).filter(self.model_class.id == id).first()
    
    def get_all(self, session: Session, skip: int = 0, limit: int = 100) -> List[T]:
        return session.query(self.model_class).offset(skip).limit(limit).all()
    
    def create(self, session: Session, obj_in: T) -> T:
        session.add(obj_in)
        session.commit()
        session.refresh(obj_in)
        return obj_in
    
    def update(self, session: Session, id: int, obj_in: dict) -> Optional[T]:
        obj = self.get_by_id(session, id)
        if obj:
            for field, value in obj_in.items():
                setattr(obj, field, value)
            session.commit()
            session.refresh(obj)
        return obj
    
    def delete(self, session: Session, id: int) -> bool:
        obj = self.get_by_id(session, id)
        if obj:
            session.delete(obj)
            session.commit()
            return True
        return False
