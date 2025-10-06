from fastapi import FastAPI
from routes.user import user

app = FastAPI()

@app.get("/")
async def read_root():
    return {"message": "Welcome to the AI Fitness App!"}

app.include_router(user)