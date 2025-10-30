from fastapi import Depends
from config import SessionLocal
from DataAccessLayer.unit_of_work import UnitOfWork
from BusinessLogicLayer.services.schedule_service import ScheduleService
from BusinessLogicLayer.services.user_service import UserService


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_unit_of_work(db = Depends(get_db)):
    return UnitOfWork(db)


def get_schedule_service(uow = Depends(get_unit_of_work)):
    return ScheduleService(uow)


def get_user_service(uow = Depends(get_unit_of_work)):
    return UserService(uow)
