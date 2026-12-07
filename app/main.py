from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import PORT
from app.api.routes import health, bos

app = FastAPI(
    title="ERP BOS Service",
    description="Business Operating System API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router, prefix="/api/bos")
app.include_router(bos.router, prefix="/api/bos")

@app.get("/")
async def root():
    return {"message": "ERP BOS Service is running"}