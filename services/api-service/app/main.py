"""
Main entry point for the GenAI Platform API Service.

Responsibilities:
- Initialize FastAPI application
- Configure middleware (CORS, logging)
- Register API routers
- Provide health check endpoint
- Prepare platform for AI services (RAG, Graph, Agents)
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.health import router as health_router

# --------------------------------------------------
# Create FastAPI application
# --------------------------------------------------

app = FastAPI(
    title="GenAI Platform API",
    version="0.1.0",
    description="Vendor Neutral Generative AI Platform"
)

# --------------------------------------------------
# CORS Middleware
# --------------------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --------------------------------------------------
# Register routers
# --------------------------------------------------

app.include_router(health_router, prefix="/health", tags=["Health"])


# --------------------------------------------------
# Root endpoint
# --------------------------------------------------

@app.get("/")
def root():
    return {
        "message": "GenAI Platform API running"
    }