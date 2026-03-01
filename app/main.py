import os
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from app.database import connect_db, close_db
from app.routers import auth, profile, meal_plan, daily_log, weekly_summary

load_dotenv()


@asynccontextmanager
async def lifespan(app: FastAPI):
    await connect_db()
    yield
    await close_db()


app = FastAPI(title="NutriPlan API", version="1.0.0", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        os.getenv("CORS_ORIGIN", "http://localhost:3000"),
        "http://localhost:3001",
        "http://localhost:3002",
        "http://192.168.29.193:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(auth.router)
app.include_router(profile.router)
app.include_router(meal_plan.router)
app.include_router(daily_log.router)
app.include_router(weekly_summary.router)


@app.get("/api/health")
async def health_check():
    return {"status": "ok"}
