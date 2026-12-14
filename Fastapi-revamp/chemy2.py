from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base, Session
from fastapi import FastAPI, Depends, HTTPException
# db url 
DATABASE_URL="sqlite:///./test2.db"

# making server 
app=FastAPI()

# connecting py to sql via engine 
engine=create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# session is visit to db 
sessionlocal=sessionmaker(bind=engine)

# parent class inherited by model 
Base=declarative_base()

class Todos(Base):
    __tablename__="Todos"
    id=Column(Integer, primary_key=True, index=True)
    title=Column(String)
    completed=Column(String)

    # schema finished ->create tables from schema
Base.metadata.create_all(bind=engine)

def get_db():
    # call for creating one instance of db 
    db=sessionlocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def home(db:Session=Depends(get_db)):
    return {
        "messsage":"db connected sucessfully"
    }


# Creating API to save data in db  - Create

@app.post("/todos")
def create_todo(title:str , db:Session=Depends(get_db)):
    # creating object instance of schema model 
    todo=Todos(title=title, completed="False")
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return {
        "message":"Todo Created Sucessfully",
        "data":todo
    }

# Creating api to fetch table data - Read
@app.get("/todos")
def get_todos(db:Session=Depends(get_db)):
    todos=db.query(Todos).all()
    return {
        "Todos available:": len(todos),
        "data":todos
    }

# fetching data based on id  - Read
@app.get("/todos/{todo_id}")
def get_todo(todo_id:int, db:Session=Depends(get_db)):
    todo=db.query(Todos).filter(Todos.id == todo_id).first()

    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo

# fetching n updating data - Update
@app.put("/todos/{todo_id}")
def update_todo(todo_id:int, title:str, db:Session=Depends(get_db)):
    todo=db.query(Todos).filter(Todos.id == todo_id).first()
    
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    todo.title=title
    db.commit()
    db.refresh(todo)
    return {
        "message": "Todo Updated Sucessfully",
        "data": todo
    }

# deleting todo - Deelete

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id:int, db:Session=Depends(get_db)):
    todo=db.query(Todos).filter( Todos.id == todo_id).first()
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    db.delete(todo)
    db.commit()


    return {
        "message": "Todo has been deleted sucessfully"
    }


