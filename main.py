from fastapi import FastAPI

from database import Base, engine
from models import student, user  
from routes import auth, student as student_routes

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Student Management API",
    version="2.0.0",
    description="FastAPI + JWT auth + role-based access + paginated CRUD",
)

app.include_router(auth.router)
app.include_router(student_routes.router)


@app.get("/", tags=["Health"])
def root():
    return {"status": "ok", "docs": "/docs"}