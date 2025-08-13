from fastapi import FastAPI
import httpx

app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Hello from middleware"}
