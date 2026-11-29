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

if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)