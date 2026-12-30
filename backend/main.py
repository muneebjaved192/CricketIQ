from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.config import CORS_ORIGINS
from backend.routers import chat, prediction, statistics, system

app = FastAPI(
    title="CricketIQ API",
    description="PSL Cricket Performance and Match Intelligence",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)

for module in (system, statistics, prediction, chat):
    app.include_router(module.router)
