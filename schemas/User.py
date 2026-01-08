from pydantic import EmailStr, Field, BaseModel


class Create_User_Schema(BaseModel):
    email:EmailStr
    password:str=Field(min_length=6)
    name:str
    
class Read_User_Schema(BaseModel):
    id: int
    email:str
    password:str
    name:str
    
class Update_User_Schama():
    email:EmailStr
    password:str=Field(min_length=6)
    name: str
    