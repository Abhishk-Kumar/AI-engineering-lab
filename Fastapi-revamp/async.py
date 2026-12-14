from fastapi import FastAPI
import asyncio

app=FastAPI()


@app.get("/")
async def home():
    await asyncio.sleep(15)
    return {
        "mesg": "Async API"
    }