from fastapi import APIRouter

from fastapi.exceptions import HTTPException
from services.auth import EmailTakenError
from services.user import UserService
from dto.user import UserRead, UserUpdate

router = APIRouter(prefix = "/user" , tags = ["user"])
user_service = UserService()

@router.patch("/")
def update_user(user:UserUpdate, user_id: int):
    try:
        return user_service.update_user(user, user_id)
    except EmailTakenError:
        raise HTTPException(status_code = 409, detail ="Email already registered")

@router.get("/", response_model= UserRead)
def get_user(user_id: int):
    return user_service.get_user(user_id)

@router.delete("/", status_code = 204)
def delete_user(user_id: int):
    return user_service.delete_user(user_id)