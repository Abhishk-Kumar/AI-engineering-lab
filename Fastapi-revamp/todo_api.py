from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

class Todo_Schema(BaseModel):
    id:int
    name:str
    completed:bool

todos =[]

# Crud api -post
@app.post("/todos")
def create_todo(todo:Todo_Schema):
    todos.append(todo)
    return {
        "mesg": "todo created sucessfully",
        "data": todo
    }

@app.get("/todos")
def get_todo():
    return todos

@app.get("/todos/{todo_id}")
def get_specificdata(todo_id:int):
    for todo in todos:
        if todo.id == todo_id:
            return todo
    return {"error": "todo not found"}

@app.put("/todos/{todo_id}")
def update_todo(todo_id:int, updated_todo:Todo_Schema):
    for index, todo in enumerate(todos):
        if todo.id == todo_id:
            todos[index]= updated_todo
            return {
                "mesg": "todo updated sucesfully",
                "data": updated_todo
            }
    return {"error": "process failed"}

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id:int):
    for index, todo in enumerate(todos):
        if todo.id == todo_id:
            todos.pop(index)
            return {"mesg":" done"}
    return {"error": "issue"}