from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import (
    student_routes,
    teacher_routes,
    dashboard_routes,
    class_teachers,
    headmaster_routes
)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(student_routes.router, prefix="/students")
app.include_router(teacher_routes.router, prefix="/teachers")
app.include_router(dashboard_routes.router)
app.include_router(class_teachers.router, prefix="/class-teachers")
app.include_router(headmaster_routes.router, prefix="/headmaster")

@app.get("/")
def home():
    return {"message": "Backend running successfully"}