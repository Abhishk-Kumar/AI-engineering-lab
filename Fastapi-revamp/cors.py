from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
# from dotenv import load_dotenv
# import os
from config import settings

# load_dotenv()


app=FastAPI()

# origins=os.getenv("ORIGINS")
# DB_URL=os.getenv(DB_URL)
# secretkey=os.getenv("SECRET_KEY")

origins=settings.origins

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_headers=["*"],
    allow_methods=["*"]
    )

@app.get("/")
def home():
    return {
        "message": "cors api working properly"
    }
