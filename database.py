from motor.motor_asyncio import AsyncIOMotorClient
from bson.objectid import ObjectId
from typing import List, Optional

MONGO_DETAILS = "mongodb://localhost:27017"

client = AsyncIOMotorClient(MONGO_DETAILS)
database = client.todo_db
todo_collection = database.get_collection("todos")

# Helper to convert Mongo document to dict
def todo_helper(todo) -> dict:
    return {
        "id": str(todo["_id"]),
        "title": todo["title"],
        "description": todo.get("description", ""),
        "completed": todo.get("completed", False)
    }

# Get all todos
async def get_all_todos() -> List[dict]:
    todos = []
    async for todo in todo_collection.find():
        todos.append(todo_helper(todo))
    return todos

# Get todo by id
async def get_todo_by_id(todo_id: str) -> Optional[dict]:
    todo = await todo_collection.find_one({"_id": ObjectId(todo_id)})
    if todo:
        return todo_helper(todo)
    return None

# Create todo
async def create_todo(todo_data: dict) -> dict:
    new_todo = await todo_collection.insert_one(todo_data)
    created_todo = await todo_collection.find_one({"_id": new_todo.inserted_id})
    return todo_helper(created_todo)

# Update todo
async def update_todo(todo_id: str, data: dict) -> Optional[dict]:
    await todo_collection.update_one({"_id": ObjectId(todo_id)}, {"$set": data})
    todo = await todo_collection.find_one({"_id": ObjectId(todo_id)})
    if todo:
        return todo_helper(todo)
    return None

# Delete todo
async def delete_todo(todo_id: str):
    await todo_collection.delete_one({"_id": ObjectId(todo_id)})