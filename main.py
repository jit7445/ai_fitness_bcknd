from fastapi import FastAPI
from routes.user import user
from fastapi.middleware.cors import CORSMiddleware
from routes.workout_plan import workout_plan
from routes.gen_plan import diet_plan as gen_plan

app = FastAPI(
    title="AI Fitness App",
    description="API backend for managing users, diet plans, and workout plans.",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allow all HTTP methods (GET, POST, PUT, DELETE, etc.)
    allow_headers=["*"],  # Allow all headers
)
@app.get("/")
async def read_root():
    return {"message": "Welcome to the AI Fitness App!"}

# Include all routers
app.include_router(user, prefix="/user", tags=["User"])

app.include_router(gen_plan, prefix="/user", tags=["Generate Plan"])
app.include_router(workout_plan, prefix="/workout_plan", tags=["Workout Plan"])
