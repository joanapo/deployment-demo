from fastapi import FastAPI
import random
import uvicorn

app = FastAPI()


@app.get("/recommendations")
async def recommendations():
    return {"recommendation": random.randint(1, 10)}

@app.get("/")
async def root():
    return {"healthy": True}