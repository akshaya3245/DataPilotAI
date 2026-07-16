from fastapi import FastAPI
from app.api.upload import router as upload_router

app = FastAPI(
    title="DataPilot AI API",
    description="Backend API for DataPilot AI",
    version="1.0.0"
)

app.include_router(upload_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to DataPilot AI",
        "version": "1.0.0",
        "status": "Running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }