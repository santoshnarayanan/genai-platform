genai-platform/
│
├── README.md
│   # Main documentation for the platform
│   # Explains architecture, setup instructions and development workflow
│
├── .env
│   # Local environment configuration
│   # Contains secrets like OpenAI key, DB credentials
│
├── .env.example
│   # Template for environment variables
│   # Used by developers to create their local .env file
│
├── .gitignore
│   # Prevents committing build artifacts, secrets, node_modules etc.
│
├── docker-compose.yml
│   # Defines entire local platform stack:
│   # API service
│   # Model gateway
│   # Worker services
│   # PostgreSQL
│   # Neo4j
│   # RabbitMQ
│   # Vector database
│
├── Makefile
│   # Shortcuts for common commands
│   # Example:
│   # make start
│   # make stop
│   # make test
│
├── docs/
│   ├── architecture.md
│   │   # High level system architecture explanation
│   │
│   ├── api-spec.md
│   │   # API documentation for platform endpoints
│   │
│   └── development-guide.md
│       # Local development setup and coding guidelines
│
├── infrastructure/
│
│   ├── docker/
│   │
│   │   ├── api.Dockerfile
│   │   │   # Container definition for FastAPI API service
│   │
│   │   ├── model-gateway.Dockerfile
│   │   │   # Container for Model Gateway service
│   │
│   │   ├── worker.Dockerfile
│   │   │   # Container for background AI workers
│   │
│   │   └── frontend.Dockerfile
│   │       # Container for React frontend
│
│   ├── terraform/
│   │
│   │   ├── modules/
│   │   │   # Reusable Terraform infrastructure modules
│   │
│   │   └── environments/
│   │       ├── local/
│   │       │   # Local infrastructure config
│   │       ├── azure/
│   │       │   # Azure deployment configuration
│   │       └── aws/
│   │           # AWS deployment configuration
│
│   └── scripts/
│       ├── init_db.sh
│       │   # Initializes PostgreSQL schema
│       │
│       ├── start_local.sh
│       │   # Starts platform locally
│       │
│       └── seed_data.sh
│           # Inserts demo data into DB
│
├── platform/
│   # Shared platform libraries used by all services
│
│   ├── database/
│   │   ├── postgres.py
│   │   │   # PostgreSQL connection manager
│   │   │
│   │   └── neo4j.py
│   │       # Neo4j graph database client
│
│   ├── messaging/
│   │   └── rabbitmq_client.py
│   │       # RabbitMQ messaging client
│   │       # Used for async job queues
│
│   ├── vector/
│   │   └── qdrant_client.py
│   │       # Vector database client
│
│   └── observability/
│       ├── metrics.py
│       │   # Prometheus metrics integration
│       │
│       └── tracing.py
│           # OpenTelemetry tracing
│
├── schemas/
│
│   ├── postgres/
│   │   └── init.sql
│   │       # Initial database schema
│
│   ├── neo4j/
│   │   └── graph_schema.cypher
│   │       # Graph DB schema definitions
│
│   └── vector/
│       └── collections.json
│           # Vector DB collection definitions
│
├── services/
│
│   ├── api-service/
│   │
│   │   ├── app/
│   │   │
│   │   │   ├── main.py
│   │   │   # FastAPI application entry point
│   │   │
│   │   │   ├── config.py
│   │   │   # Loads environment configuration
│   │   │
│   │   │   ├── dependencies.py
│   │   │   # Dependency injection for DB, services etc.
│   │   │
│   │   │   ├── api/
│   │   │   │
│   │   │   │   ├── health.py
│   │   │   │   # Health check endpoint
│   │   │   │
│   │   │   │   ├── chat_routes.py
│   │   │   │   # Chat AI endpoints
│   │   │   │
│   │   │   │   ├── rag_routes.py
│   │   │   │   # RAG query endpoints
│   │   │   │
│   │   │   │   └── graph_routes.py
│   │   │   │       # Graph query endpoints
│   │   │
│   │   │   ├── services/
│   │   │   │
│   │   │   │   ├── chat_service.py
│   │   │   │   # Handles chat requests
│   │   │   │
│   │   │   │   ├── rag_service.py
│   │   │   │   # Handles retrieval augmented generation
│   │   │   │
│   │   │   │   └── graph_service.py
│   │   │   │       # Handles knowledge graph queries
│   │   │
│   │   │   ├── repositories/
│   │   │   │
│   │   │   │   ├── postgres_repository.py
│   │   │   │   # Data persistence layer
│   │   │   │
│   │   │   │   └── neo4j_repository.py
│   │   │   │       # Graph query repository
│   │   │
│   │   │   ├── models/
│   │   │   │
│   │   │   │   ├── request_models.py
│   │   │   │   # API request schemas
│   │   │   │
│   │   │   │   └── response_models.py
│   │   │   │       # API response schemas
│   │   │
│   │   │   └── utils/
│   │   │       ├── prompt_utils.py
│   │   │       # Prompt formatting utilities
│   │   │
│   │   │       └── token_utils.py
│   │   │           # Token counting and limits
│   │
│   │   ├── tests/
│   │   # API service tests
│   │
│   │   └── requirements.txt
│
│
│   ├── model-gateway/
│   │
│   │   ├── app/
│   │   │
│   │   │   ├── main.py
│   │   │   # Gateway API entry
│   │   │
│   │   │   ├── gateway.py
│   │   │   # Central model abstraction layer
│   │   │
│   │   │   ├── providers/
│   │   │   │
│   │   │   │   ├── openai_provider.py
│   │   │   │   # OpenAI integration
│   │   │   │
│   │   │   │   ├── azure_provider.py
│   │   │   │   # Azure OpenAI integration
│   │   │   │
│   │   │   │   ├── bedrock_provider.py
│   │   │   │   # AWS Bedrock integration
│   │   │   │
│   │   │   │   └── local_provider.py
│   │   │       # Local models (Ollama / HF)
│   │
│   │   ├── embeddings/
│   │   │   └── embedding_service.py
│   │   │   # Embedding generation
│   │
│   │   └── schemas/
│   │       └── llm_models.py
│   │       # LLM request/response schema
│
│
│   ├── worker-service/
│   │
│   │   ├── app/
│   │   │
│   │   │   ├── worker.py
│   │   │   # Worker entrypoint
│   │   │
│   │   │   ├── consumers/
│   │   │   │   └── rabbitmq_consumer.py
│   │   │   # Queue consumer
│   │   │
│   │   │   ├── tasks/
│   │   │   │
│   │   │   │   ├── embedding_task.py
│   │   │   │   # Generates embeddings
│   │   │   │
│   │   │   │   ├── ingestion_task.py
│   │   │   │   # Processes uploaded files
│   │   │   │
│   │   │   │   └── rag_task.py
│   │   │   │       # RAG pipelines
│   │   │
│   │   │   └── utils/
│   │   │       └── chunking.py
│   │   │       # Text chunking utilities
│
│
├── frontend/
│
│   └── web-app/
│
│       ├── public/
│       │   # Static assets
│
│       ├── src/
│       │
│       │   ├── components/
│       │   │
│       │   │   ├── ChatWindow.tsx
│       │   │   # Chat UI component
│       │   │
│       │   │   ├── QueryInput.tsx
│       │   │   # Input box for prompts
│       │   │
│       │   │   └── GraphViewer.tsx
│       │   │   # Visualization of graph data
│       │
│       │   ├── pages/
│       │   │
│       │   │   ├── Home.tsx
│       │   │   # Landing page
│       │   │
│       │   │   └── Chat.tsx
│       │   │   # AI chat interface
│       │
│       │   ├── services/
│       │   │   └── apiClient.ts
│       │   │   # HTTP client for backend APIs
│       │
│       │   ├── hooks/
│       │   │   └── useChat.ts
│       │   │   # React hook managing chat state
│       │
│       │   ├── store/
│       │   │   └── chatStore.ts
│       │   │   # Global chat state (Zustand or Redux)
│       │
│       │   ├── types/
│       │   │   └── apiTypes.ts
│       │   │   # Shared TypeScript types
│       │
│       │   └── App.tsx
│       │       # Root React component
│
│       ├── package.json
│       │   # Node dependencies
│
│       └── vite.config.ts
│           # Vite build configuration
│
└── data/
    ├── documents/
    │   # Uploaded files for ingestion
    │
    ├── embeddings/
    │   # Generated embeddings
    │
    └── uploads/
        # Temporary uploaded files