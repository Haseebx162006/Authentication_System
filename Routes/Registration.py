from fastapi import APIRouter,HTTPException,status
from models.User import User
from schemas.User import Create_User_Schema, Read_User_Schema
from fastapi import Depends
from sqlalchemy.orm import Session
from core.database import get_db
from CRUD.crud import get_user_by_email,create_user
from fastapi.security import OAuth2PasswordRequestForm
from core.security import verify_password


router=APIRouter()

@router.post("/signup",response_model=Read_User_Schema)
def Signup(user: Create_User_Schema,db:Session=Depends(get_db)):
    existing_user=get_user_by_email(email=user.email,db=db)
    if existing_user:
        raise HTTPException(status_code=status.HTTP_406_NOT_ACCEPTABLE,detail="User Already exists")
    
    new_user= create_user(name=user.name,email=user.email,password=user.password,db=db)
    
    return new_user


@router.post("/login")
def Login(form_data:OAuth2PasswordRequestForm=Depends(),db:Session=Depends(get_db)):
    user= get_user_by_email(email=form_data.username, db=db)
    if not user:
        return {"Error"}
    if not verify_password(form_data.password,user.password):
        return {"Error"}
    
    
    return user