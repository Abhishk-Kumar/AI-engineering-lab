from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.staticfiles import StaticFiles
import os
import shutil

app=FastAPI()

# make upload directory  step1 
UPLOAD_DIR="uploads"
if not os.path.exists(UPLOAD_DIR):
    os.makedirs(UPLOAD_DIR)

# static files setup  step2
#URL: HTTP://127.0.0.1:8080/FILES/<FILEnAME>

app.mount("/files", StaticFiles(directory=UPLOAD_DIR), name="files")

# upload api ... means necessary file no default value for it
@app.post("/upload")
def upload_file(file: UploadFile= File(...)):
    filename=file.filename
    file_path=os.path.join(UPLOAD_DIR, filename)
    if not filename:
            raise HTTPException(status_code=404, detail="file not uploaded")
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
       
        return {
            "message": "file uploaded sucessfully",
            "filename": filename,
            "filepath": f"http://127.0.0.1:8000/files/{filename}"
        }
    
# step4 get file 
@app.get("/files/{filename}")
def get_file(filename:str):
    file_path=os.path.join(UPLOAD_DIR, filename)
    if not os.path.exists(file_path):
       raise HTTPException(status_code=400, detail="file not found")
    return {
        "message": "file fetched sucessfully",
        "file_url": f"http://127.0.0.1:8000/files/{filename}"

    }

@app.get("/")
def home():
    return {
        "mesg": "api working with file"
    }
    