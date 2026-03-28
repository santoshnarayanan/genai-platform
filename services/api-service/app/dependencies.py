"""
Dependency injection module for the GenAI Platform API.

Responsibilities:
- Provide shared dependencies for FastAPI routes
- Initialize database connections
- Initialize messaging clients
- Initialize vector database client
- Provide application settings

These dependencies are reused across API endpoints.
"""

from typing import Generator

from fastapi import FastAPI, Depends
from neo4j import GraphDatabase
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
import pika
from qdrant_client import QdrantClient
from app.config import Settings, get_settings

# ------------------------------------------------------
# Settings Dependency
# ------------------------------------------------------

def get_app_settings() -> Settings:
    """
    Provides application configuration settings.
    """
    return get_settings()

# ------------------------------------------------------
# POSTGRESQL DEPENDENCY
# ------------------------------------------------------

def get_postgres_engine(settings: Settings = Depends(get_app_settings)):
    """
    Creates SQLAlchemy engine for PostgreSQL.
    """
    database_url = (
        f"postgresql://{settings.POSTGRES_USER}:{settings.POSTGRES_PASSWORD}@{settings.POSTGRES_HOST}:{settings.POSTGRES_PORT}/{settings.POSTGRES_DB}"
    )
    engine  = create_engine(database_url, pool_pre_ping=True)

    return engine

def get_db_session( engine=Depends(get_postgres_engine)) -> Generator[Session, None, None]:
    """
    Provides database session for API routes.
    """
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()

# ------------------------------------------------------
# NEO4J DEPENDENCY
# ------------------------------------------------------

def get_neo4j_driver(settings: Settings = Depends(get_app_settings)):
    """
    Creates Neo4j driver for graph database operations.
    """
    driver = GraphDatabase.driver(
        settings.NEO4J_URI,
        auth=(settings.NEO4J_USER, settings.NEO4J_PASSWORD)
    )
    return driver

# ------------------------------------------------------
# RABBITMQ DEPENDENCY
# ------------------------------------------------------

def get_rabbitmq_connection(settings: Settings = Depends(get_app_settings)):
    """
    Creates RabbitMQ connection for message queue operations.
    """
    connection = pika.BlockingConnection(
        pika.ConnectionParameters(
            host=settings.RABBITMQ_HOST,
            port=settings.RABBITMQ_PORT,
            credentials=pika.PlainCredentials(settings.RABBITMQ_USER, settings.RABBITMQ_PASSWORD)
        )
    )
    return connection

# ------------------------------------------------------
# QDRANT VECTOR DB DEPENDENCY
# ------------------------------------------------------

def get_qdrant_client(settings: Settings = Depends(get_app_settings)):
    """
    Creates Qdrant client for vector database operations.
    """
    client = QdrantClient(
        host=settings.QDRANT_HOST,
        port=settings.QDRANT_PORT
    )
    return client

# ------------------------------------------------------