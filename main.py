from fastapi import FastAPI
from routes import app_routes

app = FastAPI()

app.include_router(app_routes.router)

@app.get("/")
async def root():
    return {"message": "Welcome to TravelEase API!"}

