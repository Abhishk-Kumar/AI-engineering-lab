from fastapi import FastAPI, Header, Depends, HTTPException
from datetime import datetime, timezone, timedelta
from jose import jwt


app=FastAPI()

ALGORITHM="HS256"
SECRET_KEY="mysecretkey"

@app.get("/")
def home():
    return {
        "mesg": "api working"
    }
# create token 

def create_token(data:dict):
    # making shally copy od dict to update it with sxpiry time 
    to_encode=data.copy()
    # current ime +30 minute duration of token 
    expiry_time=datetime.now(timezone.utc) + timedelta(minutes=30)
    to_encode.update({"exp": expiry_time})

    token=jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return token

# login api for sending data 
@app.post("/login")
def login(username:str, password:str):

    if username != "admin" or password != "1234":
        raise HTTPException(status_code=401, detail="invalid username or password")
    token=create_token({"sub": username})
    return {
        "message": "Authentication sucessfull",
        "acess_token": token
        }

# token verify function 

def verify_token(token: str =Header(None)):
    try:
        payload=jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except:
        raise HTTPException(status_code=401, detail="authentication failed / invalid or expired token")


# protected route 
@app.get("/secure")
def secure(user_payload = Depends(verify_token)):
    return {
        "message": "Authentication sucessfull",
        "user" : user_payload
    }


    
    