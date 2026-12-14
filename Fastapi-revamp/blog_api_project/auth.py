from jose import JWTError, jwt
from fastapi import HTTPException, Depends
from fastapi.security import OAuth2PasswordBearer
from datetime import timedelta, timezone, datetime

SECRET_KEY="MYSECRETKEY"
ALGORITHM="HS256"
TOKEN_EXPIRE_IN_MINUTES=30

oauth_schema=OAuth2PasswordBearer(tokenUrl="login")

def create_token(data:dict):
    to_encode=data.copy()
    expire_time=time.now(timezone.utc)+ timedelta(minutes=TOKEN_EXPIRE_IN_MINUTES)
    to_encode.update({
        "exp":expire_time
    })
    token=jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return token

def verify_token(token:str):
    try:
        payload=jwt.decode(toke, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")
    