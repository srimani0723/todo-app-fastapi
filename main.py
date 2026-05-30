from fastapi import FastAPI
from models import Todo

app = FastAPI()

todos = [
    
    # normal class constructor
    # Todo(1,"Buy groceries",False)
    
    # pydantic representaion
    Todo(id=1, description="Buy groceries", completed=False),
    Todo(id=2, description="Complete FastAPI Project",completed=True)
]

@app.get("/")
def home():
    return {"message": "Jai Shree Ram!"}

@app.get("/todos")
def get_todos():
    return todos

@app.get("/todos/{id}")
def get_todo(id:int):
    for todo in todos:
        if todo.id == id:
            return todo
    return "not found"

@app.post("/todos")
def create_todo(todo:Todo):
    todos.append(todo)
    return {"message": "Todo created successfully!"}

@app.put("/todos")
def edit_todo(id:int,todo:Todo):
    for t in range(len(todos)):
        if todos[t].id == id:
            todos[t] = todo
            return "todo updated successfully!"
    return "todo not found"

@app.delete("/todos")
def delete_todo(id:int):
    for t in range(len(todos)):
        if todos[t].id == id:
            del todos[t]
            return "Todo deleted successfully!"
    return "todo not found"