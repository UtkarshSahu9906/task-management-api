from fastapi import FastAPI

from app.database.connection import engine, Base
from app.models.task import Task
from app.routers import task

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Task Management API",
    description="A simple REST API to manage daily tasks",
    version="1.0.0"
)

app.include_router(task.router)


@app.get("/")
def home():
    return {"message": "Welcome to Task Management API"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}
