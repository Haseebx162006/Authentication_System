from fastapi import FastAPI
from Routes import Registration
from core.database import Base, engine
app=FastAPI()
Base.metadata.create_all(bind=engine)
app.include_router(Registration.router)

