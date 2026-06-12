import sys
import os
# Add root path to sys.path to resolve 'src' imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.config import settings
from src.adapters.driving.router import router as product_router, user_router, document_router, userauts_router

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="A FastAPI backend structured with Ports & Adapters architecture.",
    version="1.0.0"
)

# Configure CORS for Angular frontend consumption
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routes
app.include_router(product_router, prefix="/api")
app.include_router(user_router, prefix="/api")
app.include_router(document_router, prefix="/api")
app.include_router(userauts_router, prefix="/api")

@app.get("/")
def read_root():
    return {
        "message": "Welcome to the FastAPI Hexagonal Architecture API",
        "docs": "/docs",
        "status": "online"
    }

if __name__ == "__main__":
    uvicorn.run(
        "src.main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=True
    )
