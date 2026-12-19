from fastapi import APIRouter,Depends,status
from src.user.dtos import UserSchema,UserResponseSchema,LoginSchema
from src.user import controllers
from src.user.utils.db import get_db
user_routes=APIRouter(prefix="/user")



@user_routes.post("/register",response_model=UserResponseSchema,status_code=status.HTTP_201_CREATED)
def register(body:UserSchema,db=Depends(get_db)):
    return controllers.register(body,db)


@user_routes.post("/login",status_code=status.HTTP_200_OK)
def login(body:LoginSchema,db=Depends(get_db)):
    return controllers.login_user(body,db)

