from dotenv import load_dotenv
import os 

load_dotenv()

class Settings():
    origins = os.getenv("ORIGINS", "http://localhost:5173").split(",")
    DB_URL=os.getenv("DB_URL")
    secretkey=os.getenv("SECRET_KEY")

settings=Settings()