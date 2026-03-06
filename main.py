from fastapi import FastAPI
from database import engine, Base
from routes.student import router as student_router
from routes.auth import router as auth_router
import models.student

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(auth_router)
app.include_router(student_router)

#.\venv\Scripts\python.exe -m uvicorn main:app
