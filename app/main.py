from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import frame_routes
from app.api.routes.generate_routes import router as generate_router

app = FastAPI(title="AI Mirror", version="1.0.0")

# -----------------------------
# CORS CONFIG (IMPORTANT FIX)
# -----------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],  # Angular frontend
    allow_credentials=True,
    allow_methods=["*"],  # GET, POST, OPTIONS, etc
    allow_headers=["*"],
)

# routes
app.include_router(frame_routes.router)
app.include_router(generate_router)