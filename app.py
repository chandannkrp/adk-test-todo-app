from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
from typing import List, Optional

app = FastAPI(title="Todo API")

class TodoCreate(BaseModel):
    title: str = Field(..., min_length=1, description="The title of the todo item")
    description: Optional[str] = Field(None, description="Optional details about the todo item")
    completed: bool = Field(False, description="Whether the todo is completed")

class TodoUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, description="The title of the todo item")
    description: Optional[str] = Field(None, description="Optional details about the todo item")
    completed: Optional[bool] = Field(None, description="Whether the todo is completed")

class Todo(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False

# In-memory list to store todos
todos_db: List[Todo] = []
current_id = 1

@app.post("/todos/", response_model=Todo, status_code=status.HTTP_201_CREATED)
def create_todo(todo_in: TodoCreate):
    global current_id
    todo = Todo(
        id=current_id,
        title=todo_in.title,
        description=todo_in.description,
        completed=todo_in.completed
    )
    todos_db.append(todo)
    current_id += 1
    return todo

@app.get("/todos/", response_model=List[Todo])
def list_todos(completed: Optional[bool] = None):
    if completed is not None:
        return [t for t in todos_db if t.completed == completed]
    return todos_db

@app.get("/todos/{todo_id}", response_model=Todo)
def get_todo(todo_id: int):
    for todo in todos_db:
        if todo.id == todo_id:
            return todo
    raise HTTPException(status_code=404, detail="Todo not found")

@app.put("/todos/{todo_id}", response_model=Todo)
def update_todo(todo_id: int, todo_in: TodoUpdate):
    for todo in todos_db:
        if todo.id == todo_id:
            if todo_in.title is not None:
                todo.title = todo_in.title
            if todo_in.description is not None:
                todo.description = todo_in.description
            if todo_in.completed is not None:
                todo.completed = todo_in.completed
            return todo
    raise HTTPException(status_code=404, detail="Todo not found")

@app.delete("/todos/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_todo(todo_id: int):
    global todos_db
    for idx, todo in enumerate(todos_db):
        if todo.id == todo_id:
            todos_db.pop(idx)
            return
    raise HTTPException(status_code=404, detail="Todo not found")
