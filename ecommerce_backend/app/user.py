from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr

    class Config:
        orm_mode = True


##
from fastapi import APIRouter, Depends
from app.dependencies import get_current_user
from app.models.user import User as UserModel

router = APIRouter(
    prefix="/users",
    tags=["users"]
)

@router.get("/me")
def read_users_me(current_user: UserModel = Depends(get_current_user)):
    return current_user
