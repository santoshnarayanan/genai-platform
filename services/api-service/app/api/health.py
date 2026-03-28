"""
Health check routes for the GenAI Platform.

Purpose:
- Verify API service is running
- Validate connections to infrastructure services
- Provide diagnostics for debugging and monitoring
"""

from sys import exception
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text

from app.dependencies import (
    get_db_session,
    get_neo4j_driver,
    get_rabbitmq_connection,
    get_qdrant_client
)

router = APIRouter()


@router.get("/", summary="Basic health check")
def basic_health():
    """
    Simple health check to confirm the API service is running.
    """
    return {"status": "ok", "service": "api-service"}

@router.get("/detailed", summary="Detailed health check")
def detailed_health(
    db: Session = Depends(get_db_session),
    neo4j_driver = Depends(get_neo4j_driver),
    rabbitmq = Depends(get_rabbitmq_connection),
    qdrant = Depends(get_qdrant_client)
):
    """
    Performs connectivity checks to all platform dependencies.
    """
    status ={
        "api": "ok",
        "postgres": "unknown",
        "neo4j": "unknown",
        "rabbitmq": "unknown",
        "qdrant": "unknown"
    }

    # -----------------------------------------
    # PostgreSQL check
    # -----------------------------------------

    try:
        with neo4j_driver.session() as session:
            session.run("RETURN 1")
        status["neo4j"] = "ok"
    except Exception:
        status["neo4j"] = "error"
    
    # -----------------------------------------
    # RabbitMQ check
    # -----------------------------------------

    try:
        if rabbitmq.is_open:
            status["rabbitmq"] = "ok"
        else:
            status["rabbitmq"] = "error"
    except Exception:
        status["rabbitmq"] = "error"
    
    # -----------------------------------------
    # Qdrant check
    # -----------------------------------------

    try:
        qdrant.get_collections()
        status["qdrant"] = "ok"
    except Exception:
        status["qdrant"] = "error"
    
    return status