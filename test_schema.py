from app.schemas.task import TaskCreate

task = TaskCreate(
    title="Learn FastAPI",
    description="Complete CRUD operations"
)

print(task.model_dump())

