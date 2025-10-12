from fastapi import APIRouter, HTTPException, Depends
from schemas.tasks_schema import Task, TaskCreate, TaskUpdate
from utils.auth import verify_token

router = APIRouter(
    prefix="/tasks",
    tags=["Tasks"],
    dependencies=[Depends(verify_token)]
)

tasks = []
task_id = 1

@router.post("/", response_model=Task, summary="Create a new task")
def create_task(task: TaskCreate):
    global task_id
    new_task = task.dict()
    new_task["id"] = task_id
    tasks.append(new_task)
    task_id += 1
    return new_task

@router.get("/", response_model=list[Task], summary="View all tasks")
def get_tasks(status: str = None, assigned_to: int = None):
    result = tasks
    if status:
        result = [t for t in result if t["status"] == status]
    if assigned_to:
        result = [t for t in result if t["assigned_to"] == assigned_to]
    return result

@router.put("/{task_id}", response_model=Task, summary="Update a task")
def update_task(task_id: int, task: TaskUpdate):
    for t in tasks:
        if t["id"] == task_id:
            t.update(task.dict(exclude_unset=True))
            return t
    raise HTTPException(status_code=404, detail="Task not found")

@router.delete("/{task_id}", summary="Delete a task")
def delete_task(task_id: int):
    for t in tasks:
        if t["id"] == task_id:
            tasks.remove(t)
            return {"message": "Task deleted successfully"}
    raise HTTPException(status_code=404, detail="Task not found")
