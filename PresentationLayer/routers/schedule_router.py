from fastapi import APIRouter, Depends, HTTPException, Query
from typing import List, Optional
from BusinessLogicLayer.services.schedule_service import ScheduleService
from BusinessLogicLayer.models.business_models import User, UserRole
from PresentationLayer.dtos.schedule_dtos import (
    ScheduleEntryCreateDTO,
    ScheduleEntryUpdateDTO,
    ScheduleEntryResponseDTO,
    ScheduleFilterDTO
)
from ..dependencies import get_schedule_service

router = APIRouter()


def get_current_user() -> User:
    return User(
        id=1,
        username="admin",
        email="admin@example.com",
        full_name="Адміністратор",
        role=UserRole.ADMINISTRATOR,
        group_id=None,
        created_at=None,
        updated_at=None
    )


@router.get("/", response_model=List[ScheduleEntryResponseDTO])
async def get_schedule_entries(
    filters: ScheduleFilterDTO = Depends(),
    schedule_service: ScheduleService = Depends(get_schedule_service),
    current_user: User = Depends(get_current_user)
):
    filter_dict = {
        "teacher_id": filters.teacher_id,
        "group_id": filters.group_id,
        "auditorium_id": filters.auditorium_id,
        "discipline_id": filters.discipline_id,
        "day_of_week": filters.day_of_week
    }
    
    entries = schedule_service.get_schedule_entries(current_user, filter_dict)
    return [ScheduleEntryResponseDTO.from_orm(entry) for entry in entries]


@router.get("/teacher/{teacher_id}", response_model=List[ScheduleEntryResponseDTO])
async def get_teacher_schedule(
    teacher_id: int,
    schedule_service: ScheduleService = Depends(get_schedule_service),
    current_user: User = Depends(get_current_user)
):
    entries = schedule_service.get_teacher_schedule(current_user, teacher_id)
    return [ScheduleEntryResponseDTO.from_orm(entry) for entry in entries]


@router.get("/group/{group_id}", response_model=List[ScheduleEntryResponseDTO])
async def get_group_schedule(
    group_id: int,
    schedule_service: ScheduleService = Depends(get_schedule_service),
    current_user: User = Depends(get_current_user)
):
    entries = schedule_service.get_group_schedule(current_user, group_id)
    return [ScheduleEntryResponseDTO.from_orm(entry) for entry in entries]


@router.post("/", response_model=ScheduleEntryResponseDTO)
async def create_schedule_entry(
    entry_data: ScheduleEntryCreateDTO,
    schedule_service: ScheduleService = Depends(get_schedule_service),
    current_user: User = Depends(get_current_user)
):
    entry = schedule_service.create_schedule_entry(
        current_user, 
        entry_data.dict()
    )
    return ScheduleEntryResponseDTO.from_orm(entry)


@router.put("/{entry_id}", response_model=ScheduleEntryResponseDTO)
async def update_schedule_entry(
    entry_id: int,
    entry_data: ScheduleEntryUpdateDTO,
    schedule_service: ScheduleService = Depends(get_schedule_service),
    current_user: User = Depends(get_current_user)
):
    update_dict = {k: v for k, v in entry_data.dict().items() if v is not None}
    entry = schedule_service.update_schedule_entry(
        current_user, 
        entry_id, 
        update_dict
    )
    return ScheduleEntryResponseDTO.from_orm(entry)


@router.delete("/{entry_id}")
async def delete_schedule_entry(
    entry_id: int,
    schedule_service: ScheduleService = Depends(get_schedule_service),
    current_user: User = Depends(get_current_user)
):
    success = schedule_service.delete_schedule_entry(current_user, entry_id)
    if success:
        return {"message": "Запис розкладу видалено"}
    else:
        raise HTTPException(status_code=404, detail="Запис розкладу не знайдено")
