from fastapi import FastAPI, Depends

from fastapi.middleware.cors import CORSMiddleware

from sqlalchemy.orm import Session
from models import Todo
from database import engine, sessionLocal
import database_models  


database_models.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials = True,
    allow_methods = ["*"],
    allow_headers = ["*"],
)

def get_db():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()
        

# initial data

todos = [
    
    # normal class constructor
    # Todo(1,"Buy groceries",False)
    
    # pydantic representaion
    Todo(description="Buy groceries", completed=False),
    Todo(description="Complete FastAPI Project",completed=True)
]

def init_db():
    db = sessionLocal()
    
    existing_count = db.query(database_models.Todo).count()
    
    if existing_count == 0:
        for todo in todos:
            db.add(database_models.Todo(**todo.model_dump()))
        db.commit()
        print("Database initialized!")
        
    db.close()
    
init_db()


# backend end-points & logics

@app.get("/todos")
def get_todos(db:Session = Depends(get_db)):
    todos = db.query(database_models.Todo).all()
    return todos

@app.get("/todos/{id}")
def get_todo(id:int, db:Session = Depends(get_db)):
    
    todo = db.query(database_models.Todo).filter(database_models.Todo.id == id).first()
    if todo:
        return todo
    return {"message": "Todo not found"}

@app.post("/todos")
def create_todo(todo:Todo, db:Session = Depends(get_db)):
    db.add(database_models.Todo(**todo.model_dump()))
    db.commit()
    return {"message": "Todo created successfully!"}

@app.put("/todos/{id}")
def edit_todo(id:int, todo_update:Todo, db:Session = Depends(get_db)):
    todo_to_update = db.query(database_models.Todo).filter(database_models.Todo.id == id).first()
    
    if todo_to_update:
        todo_to_update.description = todo_update.description
        todo_to_update.completed = todo_update.completed
        db.commit()
        db.refresh(todo_to_update)
        return {"message": "Todo updated successfully!"}
    else:
        return {"message": "todo not found"}

@app.delete("/todos/{id}")
def delete_todo(id:int, db:Session = Depends(get_db)):
    todo_to_delete = db.query(database_models.Todo).filter(database_models.Todo.id == id).first()
    if todo_to_delete:
        db.delete(todo_to_delete)
        db.commit()
        return {"message": "Todo deleted successfully!"}
    else:
        return {"message": "todo not found"}