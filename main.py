from fastapi import FastAPI, HTTPException
from lazy_object_proxy.utils_py3 import await_

from Schemas import TodoCreate, TodoUpdate
import database

app = FastAPI(title="MONGODB ASYNC To-Do API")

@app.get("/todos")
async def get_todo():
    return await database.get_all_todos()

@app.get("todos/{todo_id}")
async def get_todo(todo_id: str):
    todo = await database.get_todo_by_id(todo_id)
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo


@app.post("/todos")
async def create_todo(todo: TodoCreate):
    todo_data = todo.dict()
    todo_data["completed"] = False
    return await database.create_todo(todo_data)


@app.put("/todos/{todo_id}")
async def update_todo(todo_id: str, update: TodoUpdate):
    updated = await database.update_todo(todo_id, update.dict(exclude_unset=True))
    if not updated:
        raise HTTPException(status_code=404, detail="Todo not found")
    return updated


@app.delete("/todos/{todo_id}", status_code=204)
async def delete_todo(todo_id: str):
    await database.delete_todo(todo_id)