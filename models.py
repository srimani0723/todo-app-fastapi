from pydantic import BaseModel
from typing import Optional

class Todo(BaseModel):
    description:str
    completed:bool
    
    # no need after using pydantic, it will automatically create the constructor for us
    
    # def __init__(self, id:int, description:str, completed:bool):
    #     self.id = id
    #     self.description = description
    #     self.completed = completed