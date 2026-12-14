from fastapi import HTTPException, Depends, FastAPI 
from jose import jwt, JWTError
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm 
from datetime import timedelta, timezone, datetime
from passlib.context import CryptContext

app=FastAPI()
# pass hashing and verification setup 
pwd_context=CryptContext(schemes=["bcrypt"], deprecated="auto")

# helper fucntion 
def hash_password(password:str):
    return pwd_context.hash(password)

# fake user db 
fake_user_db={
    "admin":{
        "username": "admin",
        "hashed_password": hash_password("1234")
    }
}





# verify password- helper function 
def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

# JWT setup 
SECRET_KEY= "mysecretkeyzzzzz"
ALGORITHM="HS256"
TOKEN_EXPIRE_MINUTES=30

# OAUTH SETUP 
Oauth2_schema=OAuth2PasswordBearer(tokenUrl="login")

# create token 

def create_token(data:dict):
    to_encode=data.copy()
    expire=datetime.now(timezone.utc) + timedelta(minutes=TOKEN_EXPIRE_MINUTES)
    to_encode.update({
        "exp":expire
    })
    token=jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return token

# login- by Oauth2 form - depends here convert json form body data into form data by oauth2
@app.post("/login")
def login(form_data:OAuth2PasswordRequestForm=Depends()):
    user=fake_user_db.get(form_data.username)

    if not user or not verify_password(
        form_data.password, user["hashed_password"]):
        raise HTTPException(status_code=400, detail="invalid user or password")
    access_token=create_token({"sub": form_data.username})
    return {
        "access_token": access_token,
        "token_type": "bearer"
    }

def verify_token(token:str=Depends(Oauth2_schema)):
    try:
        payload=jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username:str=payload.get("sub")
        if username is None:
            raise HTTPException(status_code=400, detail="Invalid username or password")
        return username
    except JWTError:
        raise HTTPException(status_code=400, detail="invalid user")
    
@app.get("/secure")
def protected_route(username:str= Depends(verify_token)):
    return {
        "message": "You are sucessfully logged in to protedted route",
        "username":username
    }
    
   






