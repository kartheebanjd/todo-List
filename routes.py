from fastapi import APIRouter, HTTPException, status, Request, Response
from typing import List
from bson import ObjectId
from models import TodoModel, TodoDB
from database import get_db

router = APIRouter()

def serialize_todo(todo: dict) -> dict:
    """
    Converts a MongoDB document to a dictionary that can be used to create a TodoDB model.
    It renames `_id` to `id` and ensures all fields are present.
    """
    return {
        "id": str(todo.get("_id")),
        "title": todo.get("title"),
        "description": todo.get("description"),
        "completed": todo.get("completed", False),
    }

@router.post("/todos", response_model=TodoDB, status_code=status.HTTP_201_CREATED)
async def create_todo(request: Request, todo: TodoModel):
    """Create a new todo item."""
    db = get_db(request.app)
    todo_dict = todo.dict()
    result = await db.todos.insert_one(todo_dict)
    created = await db.todos.find_one({"_id": result.inserted_id})
    return serialize_todo(created)

@router.get("/todos", response_model=List[TodoDB])
async def list_todos(request: Request):
    """Return a list of all todo items."""
    db = get_db(request.app)
    todos = []
    cursor = db.todos.find()
    async for doc in cursor:
        todos.append(serialize_todo(doc))
    return todos

@router.get("/todos/{id}", response_model=TodoDB)
async def get_todo(request: Request, id: str):
    """Get a single todo item by its ID."""
    db = get_db(request.app)
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=400, detail="Invalid ID format")
    
    todo = await db.todos.find_one({"_id": ObjectId(id)})
    if not todo:
        raise HTTPException(status_code=404, detail=f"Todo with id {id} not found")
    
    return serialize_todo(todo)

@router.put("/todos/{id}", response_model=TodoDB)
async def update_todo(request: Request, id: str, todo: TodoModel):
    """Update an existing todo item."""
    db = get_db(request.app)
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=400, detail="Invalid ID format")

    update_data = todo.dict(exclude_unset=True)
    
    result = await db.todos.update_one({"_id": ObjectId(id)}, {"$set": update_data})
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail=f"Todo with id {id} not found")
        
    updated_todo = await db.todos.find_one({"_id": ObjectId(id)})
    return serialize_todo(updated_todo)

@router.delete("/todos/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_todo(request: Request, id: str):
    """Delete a todo item."""
    db = get_db(request.app)
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=400, detail="Invalid ID format")
        
    result = await db.todos.delete_one({"_id": ObjectId(id)})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail=f"Todo with id {id} not found")
    
    return Response(status_code=status.HTTP_204_NO_CONTENT)