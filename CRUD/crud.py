from core.security import hash_password
from models.User import User
from fastapi import Depends,HTTPException,status
from sqlalchemy.orm import Session
from core.database import get_db
def create_user(name: str, email: str, password:str, db:Session):
    hashed_password= hash_password(password)
    user= User(name=name,email=email,password=hashed_password)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def delete_user(id:int, db:Session):
    user= db.query(User).filter(User.id==id).first()
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Account not found")
    db.delete(user)
    db.commit()
    db.refresh(user)
    return {"Deletion done"}

def get_user_by_email(email:str,db: Session):
    return db.query(User).filter(User.email == email).first()
