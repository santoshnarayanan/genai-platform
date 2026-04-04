# GenAI Platform Architecture

## Overview

This document describes the high-level architecture of the
**Vendor-Neutral Generative AI Platform**.

The platform is designed to support:

-   Generative AI as a Service (GaaS)
-   Hybrid retrieval (Vector + Graph)
-   Asynchronous AI workloads
-   Vendor-neutral cloud deployment
-   Scalable microservices architecture

The architecture is containerized using Docker for local development and
can later map cleanly to cloud platforms such as AWS or Azure.

------------------------------------------------------------------------

# 1. Application Architecture

This diagram represents the **core application architecture implemented
in Phase 1 --- Platform Foundation**.

Key components:

-   React Frontend
-   FastAPI API Service
-   Model Gateway
-   Worker Services
-   RabbitMQ Messaging
-   Databases (PostgreSQL, Neo4j, Qdrant)

![Application Architecture](../images/phase1/application-archiecture.png)

------------------------------------------------------------------------

# 2. Generative AI as a Service (GaaS) Architecture

The platform is designed as a **Generative AI as a Service platform**
where AI capabilities are exposed as reusable services.

Examples of services:

-   Chat Completion
-   Retrieval-Augmented Generation (RAG)
-   Embedding Generation
-   Knowledge Graph Queries
-   Agent-based reasoning workflows

![GaaS Architecture](../images/phase1/gass-archiecture.png)

------------------------------------------------------------------------

# 3. Dockerized Platform Architecture

The platform runs locally using **Docker Compose**.

Each core component runs as an independent container:

-   Frontend container
-   API container
-   Worker container
-   RabbitMQ container
-   PostgreSQL container
-   Neo4j container
-   Qdrant container

![Dockerized Platform Architecture](../images/phase1/dockerize-platform.png)

------------------------------------------------------------------------

# 4. Vendor-Neutral Cloud Architecture (Azure / AWS)

The platform is designed to run locally and later deploy to cloud
providers without changing application logic.

```bash
Example cloud mappings:

  Platform Component     Azure Equivalent       AWS Equivalent
  ---------------------- ---------------------- --------------------
  API Gateway            Azure API Management   Amazon API Gateway
  Container Runtime      Azure Container Apps   ECS / EKS
  LLM Provider           Azure OpenAI           AWS Bedrock
  Vector Database        Azure AI Search        OpenSearch
  Graph Database         Neo4j Aura (Azure)     Neo4j Aura (AWS)
  Application Database   Azure PostgreSQL       Amazon RDS
  Messaging              Azure Service Bus      Amazon SQS
  Storage                Azure Blob Storage     Amazon S3
```
![Vendor Neutral Cloud Archecture](../images/phase1/vendor-neutral-cloud-mapping.png)

------------------------------------------------------------------------

# Architecture Principles

## Vendor Neutrality

The platform abstracts model providers and infrastructure services to
avoid vendor lock-in.

## Microservices Architecture

Each service runs independently and communicates through APIs or message
queues.

## Asynchronous Processing

Heavy AI tasks run asynchronously via RabbitMQ and worker services.

## Scalability

Components can scale horizontally depending on system workload.

## Cloud Portability

Architecture supports deployment across AWS, Azure, or hybrid
environments.

------------------------------------------------------------------------

# Future Architecture Enhancements

Future phases of the platform will introduce:

-   Retrieval-Augmented Generation (RAG)
-   LangGraph multi-agent orchestration
-   Temporal-like workflow engine
-   Observability (Prometheus + Grafana)
-   Infrastructure automation (Terraform)
