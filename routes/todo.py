from fastapi import APIRouter,Path,HTTPException,status,Request,Depends 
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse,RedirectResponse
from models.model import *
from models.schemas import *
from database import *
from sqlalchemy.orm import Session 

todo_router=APIRouter(prefix='/todos',tags=['todos'])
templates=Jinja2Templates(directory='templates/')

@todo_router.post('/new')
async def create_todo(
    request:Request,
    todo:TodoCreate=Depends(TodoCreate.as_form),
    db:Session=Depends(connect)):
    todo=Todo(title=todo.title,description=todo.description)
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return RedirectResponse(url="/todos/all")


@todo_router.get('/all')
async def get_all_todos(request:Request,
            db:Session=Depends(connect)
            ):
    todos=db.query(Todo).all()
    return templates.TemplateResponse('todo.html',
                                    {"request":request,'todos':todos})


