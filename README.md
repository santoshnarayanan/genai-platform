# GenAI Platform

## Overview

GenAI Platform is a modular, containerized Generative AI infrastructure
designed to support building scalable AI-powered applications. The
platform provides a foundation for developing AI services such as chat
systems, knowledge assistants, document analysis pipelines, and
AI-driven automation workflows.

The system is built using a microservices architecture and orchestrated
using Docker Compose. It integrates modern AI infrastructure components
including a vector database, message queue, graph database, and
asynchronous worker pipelines.

This repository represents **Phase 1 --- Platform Foundation**, where
the goal is to establish the infrastructure layer required to build
advanced AI capabilities in later phases.

------------------------------------------------------------------------

## Key Goals of the Project

-   Provide a **vendor‑neutral AI platform architecture**
-   Support **LLM-based applications**
-   Enable **Retrieval Augmented Generation (RAG)**
-   Allow **asynchronous AI workloads**
-   Support **knowledge graphs and vector search**
-   Build a **scalable foundation for AI agents and workflows**

------------------------------------------------------------------------

## Platform Architecture

The platform consists of several interconnected services:

Frontend (React + Vite) \| v API Service (FastAPI) \| v Model Gateway \|
v LLM Providers (OpenAI / future providers)

Async Processing \| v RabbitMQ -\> Worker Service

## Data Layer

PostgreSQL Neo4j Qdrant

------------------------------------------------------------------------

## Core Components

### Frontend (React + Vite)

Provides the user interface for interacting with the AI platform. The
frontend communicates with the API service to send requests and display
results.

### API Service (FastAPI)

The API layer serves as the main backend interface. It manages requests
from the frontend and coordinates communication with the model gateway,
databases, and worker services.

### Model Gateway

The model gateway abstracts interactions with Large Language Models. It
allows switching between providers without modifying application logic.

### Worker Service

Handles asynchronous workloads such as: - document ingestion - embedding
generation - RAG processing - AI pipeline execution

### PostgreSQL

Stores structured platform data including metadata, ingestion status,
and workflow information.

### Neo4j

Graph database used for knowledge graphs and relationship‑based
reasoning.

### RabbitMQ

Message broker used to queue background tasks for worker services.

### Qdrant

Vector database used for semantic search and embedding storage.

------------------------------------------------------------------------

## Features of the Platform

-   Containerized architecture
-   Microservices design
-   Vector search support
-   Graph knowledge modeling
-   Async task processing
-   Vendor-neutral LLM integration
-   Scalable architecture for AI agents

------------------------------------------------------------------------

## Running the Platform

Start the platform:

    docker compose up --build

Stop the platform:

    docker compose down

------------------------------------------------------------------------

## Service Endpoints

  Service         URL
  --------------- ------------------------
  Frontend        http://localhost:3000
  API             http://localhost:8001
  RabbitMQ UI     http://localhost:15672
  Neo4j Browser   http://localhost:7474
  Qdrant          http://localhost:6333

------------------------------------------------------------------------

## Future Roadmap

Upcoming phases will include:

Phase 2 -- Core Platform Services\
Phase 3 -- Document Ingestion & RAG\
Phase 4 -- Knowledge Graph Integration\
Phase 5 -- AI Agent Framework\
Phase 6 -- Advanced UI and AI workflows

------------------------------------------------------------------------

## License

This project is intended for educational and research purposes and
demonstrates how to build a production-style Generative AI platform
infrastructure.
