
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, validator
from typing import Optional

app = FastAPI()

tasks = []

class Task(BaseModel):
    id: int
    title: str
    status: str

    @validator('status')
    def status_must_be_valid(cls, v):
        valid = ['pending', 'in progress', 'completed']
        if v not in valid:
            raise ValueError("Invalid status")
        return v

# Q1 B(i) - New Model
class TaskStatus(BaseModel):
    status: str

    @validator('status')
    def status_must_be_valid(cls, v):
        valid = ['pending', 'in progress', 'completed']
        if v not in valid:
            raise ValueError("Invalid status")
        return v

@app.post("/task", status_code=201)
async def add_task(task: Task):
    tasks.append(task)
    return task
@app.get("/task")
async def get_all_tasks(status: Optional[str] = None):
    if status:
        return [task for task in tasks if task.status == status.lower()]
    return tasks

@app.get("/task/{task_id}")
async def get_task(task_id: int):
    for task in tasks:
        if task.id == task_id:
            return task
    raise HTTPException(status_code=404, detail="Task not found")

# Q1 B(i) - New Endpoint
@app.patch("/task/{task_id}/status")
async def update_task_status(task_id: int, updated_task: TaskStatus):
    for task in tasks:
        if task.id == task_id:
            task.status = updated_task.status
            return task
    raise HTTPException(status_code=404, detail="Task not found")
