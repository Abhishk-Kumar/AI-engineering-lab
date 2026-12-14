from fastapi import FastAPI, status, HTTPException, Request, Header, Depends
from fastapi.responses import JSONResponse
from pydantic import BaseModel
import time

app=FastAPI()
@app.middleware("http")
async def log_middleware(request:Request, call_next):
    start_time=time.time()
    response=await call_next(request)

    process_time=start_time-time.time()
    print(f"req url: {request.url.path} | time: {process_time}")
    return response

# @app.middleware("http")
# async def my_middleware(request: Request, call_next ):
#     print("Req received")

#     response=await call_next(request)
#     print("Response sent")
#     return response

# users=[]

# def verify_token(token:str= Header(None)):
#     if token != "msecretkey":
#         raise HTTPException(status_code=401, detail="Unauthorized")
#     return {
#         "user": "Authorized user"
#     }

# @app.get("/secure")
# def user_detail(user=Depends(verify_token)):
#     return {
#         "mesg":"secure data acessed",
#         "user": user
#     }

# def common_logic():
#     return {
#         "mesg": "executed"
#     }

# @app.get("/home")
# def data(data=Depends(common_logic)):
#     return data

# custom exception
# class UserNotFoundException(self, name)
#     def __init__(self, name:str):
#         self.name=name

# @app.exception_handler(UserNotFoundException)
# def exception_handler(request: Request, exc:UserNotFoundException):
#     return JsonResponse(status_code=404, content={"status":"error", "message": f"{exc.name} not found"})

# class UserResponse(BaseModel):
#     name:str
#     age:int

# @app.put("/users/{name}", response_model=UserRespone)
# def update_data(user_id:int, updated_user:UserRespone):
#     if name != "abhi":
#         raise UserNotFoundException(name)
#     return {
#         "name": name
#     }

















# @app.get("/")
# def home():
#     return {"mesg": "api working"}


# #path parameters
# @app.get("/users/{user_id}")
# def user_details(user_id:int):
#     return {
#         "user id": user_id
#     }
# # query parameters 
# @app.get("/details")
# def details(name:str, age:int):
#     return {
#         "name": name,
#         "age": age
#     }

# class Address(BaseModel):
#     city:str
#     pincode:int

# class User(BaseModel):
#     name:str
#     age:int
#     address: Address

# @app.post("/user_data")
# def userdata(user: User):
#     return user

# users=[]

# class User(BaseModel):
#     name:str
#     age:int
#     password:str

# class UserResponse(BaseModel):
#     name:str
#     age:int

# @app.get("/user", response_model=UserResponse)
# def get_data():
#     return {
#         "name":"abhi",
#         "age":34,
#         "password":"ab123"
#     }