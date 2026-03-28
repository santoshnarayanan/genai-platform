"""
Model Gateway Service

Purpose:
Provides a vendor-neutral interface to LLM providers such as:
- OpenAI
- Azure OpenAI
- AWS Bedrock
- Local models (future)

All AI requests from the API service should pass through this gateway.
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

import openai
import os

# ----------------------------------------------------
# Environment Configuration
# ----------------------------------------------------

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
DEFAULT_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

if OPENAI_API_KEY:
    openai.api_key = OPENAI_API_KEY

# ----------------------------------------------------
# FastAPI App
# ----------------------------------------------------

app = FastAPI(
    title="Model Gateway",
    description="LLM abstraction layer for the GenAI Platform",
    version="0.1.0"
)

# ----------------------------------------------------
# Request / Response Models
# ----------------------------------------------------


class ChatRequest(BaseModel):
    prompt: str
    model: Optional[str] = DEFAULT_MODEL
    temperature: Optional[float] = 0.7
    max_tokens: Optional[int] = 512


class ChatResponse(BaseModel):
    response: str
    model: str


# ----------------------------------------------------
# Health Check
# ----------------------------------------------------


@app.get("/health")
def health():
    return {
        "status": "ok",
        "service": "model-gateway"
    }


# ----------------------------------------------------
# Chat Completion Endpoint
# ----------------------------------------------------


@app.post("/chat", response_model=ChatResponse)
async def chat_completion(request: ChatRequest):
    """
    Sends prompt to the configured LLM provider.
    """

    if not OPENAI_API_KEY:
        raise HTTPException(
            status_code=500,
            detail="OPENAI_API_KEY not configured"
        )

    try:

        response = openai.chat.completions.create(
            model=request.model,
            messages=[
                {"role": "user", "content": request.prompt}
            ],
            temperature=request.temperature,
            max_tokens=request.max_tokens
        )

        content = response.choices[0].message.content

        return ChatResponse(
            response=content,
            model=request.model
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


# ----------------------------------------------------
# Embeddings Endpoint (Used for RAG later)
# ----------------------------------------------------


class EmbeddingRequest(BaseModel):
    text: str
    model: Optional[str] = "text-embedding-3-small"


@app.post("/embeddings")
async def create_embedding(request: EmbeddingRequest):
    """
    Generates embeddings for vector search.
    """

    try:

        embedding = openai.embeddings.create(
            model=request.model,
            input=request.text
        )

        return {
            "embedding": embedding.data[0].embedding
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )