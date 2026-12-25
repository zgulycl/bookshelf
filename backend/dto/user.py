from pydantic import BaseModel, ConfigDict, EmailStr, Field


class Signup(BaseModel):
    name: str = Field(min_length=1, max_length=50)
    email: EmailStr 
    password: str = Field(min_length=8, max_length=128)

class Login(BaseModel):
    email: EmailStr 
    password: str 

#User UPDATE
class UserUpdate(BaseModel):
    name: str |None = None 
    email: EmailStr |None = None 

#User READ
class UserRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int 
    name: str |None = None 
    email: EmailStr

class TokenResponse(BaseModel):
    access_token: str 
    token_type: str 