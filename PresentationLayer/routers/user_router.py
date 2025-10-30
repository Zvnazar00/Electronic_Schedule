from fastapi import APIRouter, Depends, HTTPException, Query
from typing import List
from BusinessLogicLayer.services.user_service import UserService
from BusinessLogicLayer.models.business_models import User, UserRole
from PresentationLayer.dtos.user_dtos import (
    UserCreateDTO,
    UserUpdateDTO,
    UserResponseDTO
)
from ..dependencies import get_user_service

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


@router.get("/", response_model=List[UserResponseDTO])
async def get_users(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    user_service: UserService = Depends(get_user_service),
    current_user: User = Depends(get_current_user)
):
    users = user_service.get_all_users(current_user, skip, limit)
    return [UserResponseDTO.from_orm(user) for user in users]


@router.get("/{user_id}", response_model=UserResponseDTO)
async def get_user(
    user_id: int,
    user_service: UserService = Depends(get_user_service),
    current_user: User = Depends(get_current_user)
):
    user = user_service.get_user_by_id(current_user, user_id)
    return UserResponseDTO.from_orm(user)


@router.get("/role/{role}", response_model=List[UserResponseDTO])
async def get_users_by_role(
    role: UserRole,
    user_service: UserService = Depends(get_user_service),
    current_user: User = Depends(get_current_user)
):
    users = user_service.get_users_by_role(current_user, role)
    return [UserResponseDTO.from_orm(user) for user in users]


@router.post("/", response_model=UserResponseDTO)
async def create_user(
    user_data: UserCreateDTO,
    user_service: UserService = Depends(get_user_service),
    current_user: User = Depends(get_current_user)
):
    user = user_service.create_user(current_user, user_data.dict())
    return UserResponseDTO.from_orm(user)


@router.put("/{user_id}", response_model=UserResponseDTO)
async def update_user(
    user_id: int,
    user_data: UserUpdateDTO,
    user_service: UserService = Depends(get_user_service),
    current_user: User = Depends(get_current_user)
):
    update_dict = {k: v for k, v in user_data.dict().items() if v is not None}
    user = user_service.update_user(current_user, user_id, update_dict)
    return UserResponseDTO.from_orm(user)


@router.delete("/{user_id}")
async def delete_user(
    user_id: int,
    user_service: UserService = Depends(get_user_service),
    current_user: User = Depends(get_current_user)
):
    success = user_service.delete_user(current_user, user_id)
    if success:
        return {"message": "Користувач видалено"}
    else:
        raise HTTPException(status_code=404, detail="Користувач не знайдено")


@router.get("/teacher/{teacher_id}/load")
async def get_teacher_load(
    teacher_id: int,
    user_service: UserService = Depends(get_user_service),
    current_user: User = Depends(get_current_user)
):
    load_info = user_service.get_teacher_load(current_user, teacher_id)
    return load_info
