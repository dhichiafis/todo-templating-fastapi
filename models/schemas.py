from datetime import datetime 
from pydantic import BaseModel
from fastapi import Form
class TodoCreate(BaseModel):
    title:str 
    description:str 
    
    
    @classmethod
    def as_form(cls,title:str=Form(...),description:str=Form(...)):
        return cls(title=title,description=description)
    
    
class TodoBase(TodoCreate):
    id:int 
    created_at:datetime 
    class Config:
        orm_mode=True 
        
        