from fastapi import APIRouter

from fastapi.exceptions import HTTPException
from services.auth import AuthService, EmailTakenError, InvalidLoginError
from dto.user import Signup, Login, TokenResponse

router = APIRouter(prefix = "/user" , tags = ["user"])
auth_service = AuthService()


@router.post("/", status_code = 201)
def create_user(data:Signup):
    try:
        return auth_service.signup(data)
    except EmailTakenError:
        raise HTTPException(status_code = 409, detail ="Email already registered")

@router.post("/", response_model= TokenResponse)
def give_token(user:Login):
    try: 
        token = auth_service.login(user)
        return TokenResponse(access_token= token, token_type= "bearer")
    except InvalidLoginError:
        raise HTTPException(status_code = 401 , detail = "Invalid email or password" )

