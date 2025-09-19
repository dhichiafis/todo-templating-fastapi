from fastapi import FastAPI,HTTPException,status 
import uvicorn 
from database import *
from routes.todo import todo_router


Base.metadata.create_all(bind=engine)
app=FastAPI()
app.include_router(todo_router)


@app.get("/")
async def home():
    return {"message":'introduction to the templating language'}

if __name__=="__main__":
    uvicorn.run("main:app",reload=True,port=8000,host="127.0.0.1")