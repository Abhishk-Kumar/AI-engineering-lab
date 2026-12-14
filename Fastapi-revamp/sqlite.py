import sqlite3
from fastapi import FastAPI

app=FastAPI()

connec=sqlite3.connect("test.db", check_same_thread=False)
# start querying sql query cursor 
cursor=connec.cursor()


# start writing query 
cursor.execute(""" 
    CREATE TABLE IF NOT EXISTS todos(
    id INTEGER PRIMARY KEY,
    Title TEXT,
    Completed TEXT
)
""")
# query saved to db 
connec.commit()

@app.get("/")
def mydata():
    return {
        "mesg":"Sqlite connected sucessfully"
    }
