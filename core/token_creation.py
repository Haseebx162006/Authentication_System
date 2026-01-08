from typing import List
from datetime import datetime, timedelta
from core.config import settings
from fastapi import Depends
from sqlalchemy.orm import Session
from jose import jwt,JWTError
from fastapi.security import OAuth2PasswordBearer
from core.database import get_db
from fastapi import HTTPException, status

from models import User
oAuth_2_scheme= OAuth2PasswordBearer(tokenUrl="token")
def create_access_token(data:dict ,expire:timedelta):
    to_encode= data.copy()
    if expire:
        expire_time=expire+ timedelta(minutes=30)
    else:
        expire_time=timedelta(minutes=30)+ datetime.utcnow()
        
    to_encode.update({
        "exp":expire_time
    })
    encoded_jwt= jwt.encode(to_encode,settings.SECRET_KEY, settings.ALGORITHM)
    return encoded_jwt

def get_current_user(token:str=Depends(oAuth_2_scheme),db:Session=Depends(get_db)):
    credential_exception= HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Unauthorized access")
    
    try:
        payload= jwt.decode(token,settings.SECRET_KEY,settings.ALGORITHM)
        user_id=payload.get("sub")
        if user_id is None:
            raise credential_exception
    except JWTError:
        raise credential_exception
    
    user= db.query(User).filter(User.id==user_id).first()
    
    return user


    
    