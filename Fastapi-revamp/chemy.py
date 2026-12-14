# Import create_engine -> creates connection between Python and DB
# Import Column -> used to create table columns
# Import String -> text datatype
# Import Integer -> number datatype
from sqlalchemy import create_engine, Column, String, Integer

# sessionmaker -> creates DB sessions (conversations with DB)
# declarative_base -> base class for all models/tables
# Session -> type hint for database session
from sqlalchemy.orm import sessionmaker, declarative_base, Session

# FastAPI -> creates API application
# Depends -> dependency injection system
from fastapi import FastAPI, Depends


# Database location
# SQLite will create test.db file if it doesn't exist
DATABASE_URL = "sqlite:///./test.db"


# Create FastAPI application instance
app = FastAPI()


# Create database engine (connection manager)
engine = create_engine(
    DATABASE_URL,

    # SQLite safety setting for FastAPI multithreading
    connect_args={"check_same_thread": False}
)


# Create session factory
# Whenever we need DB access, we create sessions from this
SessionLocal = sessionmaker(bind=engine)


# Base class that all database models inherit from
Base = declarative_base()


# Create Todo table model
class Todos(Base):

    # Actual table name inside database
    __tablename__ = "todos"

    # Primary key column
    # Unique ID for every row
    # index=True makes searching faster
    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    # Stores task title
    title = Column(String)

    # Stores completion status
    completed = Column(String)


# Create all tables defined using Base models
# If table already exists, nothing happens
Base.metadata.create_all(bind=engine)


# Dependency function
# Opens DB before request
# Closes DB after request
def get_db():

    # Create database session
    db = SessionLocal()

    try:
        # Give session to route function
        yield db

    finally:
        # Always close session after request finishes
        db.close()


# GET API endpoint
# Runs when user visits "/"
@app.get("/")
def home(

    # Automatically get database session
    db: Session = Depends(get_db)

):

    # Return JSON response
    return {
        "message": "DB connected successfully"
    }


# Creating API to save data in db - Create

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
    todos=db.query(Todo).all()
    return {
        "Todos available:": len(todos),
        "data":todos
    }

# fetching data based on id - Read
@app.get("/todos/{todo_id}")
def get_todo(todo_id:int, db:Session=Depends(get_db)):
    todo=db.query(Todos).filter(Todos.id == todo_id).first()

    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo

# fetching n updating data - Update
@app.put("/todos/{todo_id}")
def update_todo(title:str, db:Session=Depeds(get_db)):
    todo=db.query(Todos).filter(Todos.id == todo_id).first()
    
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    todo.title=title
    db.commit()
    return {
        "message": "Todo Updated Sucessfully",
        "data": todo
    }
