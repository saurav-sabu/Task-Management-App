from fastapi import APIRouter, Depends, status
from src.users.schemas import UserSchema, UserSchemaResponse
from sqlalchemy.orm import Session
from src.utils.db import get_db
from src.users import controller

user_routes = APIRouter(prefix="/user")


@user_routes.post("/register_user",response_model=UserSchemaResponse,status_code=status.HTTP_201_CREATED)
def register_user(body:UserSchema,db:Session = Depends(get_db)):
    return controller.register_user(body,db)