import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    DATABASE_URL:str= os.getenv("DATABASE_URL")
    SECRET_KEY:str=os.getenv("SECURITY_KEY")
    ALGORITHM: str=os.getenv("ALGORITHM")
    ACCESS_TOKEN_EXPIRE_MINUTES=os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES")
    
    
settings = Config()