from fastapi import APIRouter, Depends, status, Request
from src.users.schemas import UserSchema, UserSchemaResponse, LoginSchema
from sqlalchemy.orm import Session
from src.utils.db import get_db
from src.users import controller

user_routes = APIRouter(prefix="/user")


@user_routes.post("/register_user",response_model=UserSchemaResponse,status_code=status.HTTP_201_CREATED)
def register_user(body:UserSchema,db:Session = Depends(get_db)):
    return controller.register_user(body,db)

@user_routes.post("/login",status_code=status.HTTP_200_OK)
def login_user(body:LoginSchema,db:Session = Depends(get_db)):
    return controller.login_user(body,db)

@user_routes.get("/is_auth",response_model=UserSchemaResponse,status_code=status.HTTP_200_OK)
def is_authenticated(request:Request,db:Session=Depends(get_db)):
    return controller.is_authenticated(request,db)