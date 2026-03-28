# ---------------------------------------------------
# Base Python Image
# ---------------------------------------------------

    FROM python:3.11-slim

    ENV PYTHONDONTWRITEBYTECODE=1
    ENV PYTHONUNBUFFERED=1
    
    # ---------------------------------------------------
    # Working Directory
    # ---------------------------------------------------
    
    WORKDIR /app
    
    # ---------------------------------------------------
    # System Dependencies
    # ---------------------------------------------------
    
    RUN apt-get update && apt-get install -y \
        gcc \
        curl \
        build-essential \
        && rm -rf /var/lib/apt/lists/*
    
    # ---------------------------------------------------
    # Install Python Dependencies
    # ---------------------------------------------------
    
    COPY services/worker-service/requirements.txt .
    
    RUN pip install --no-cache-dir -r requirements.txt
    
    # ---------------------------------------------------
    # Copy Worker Code
    # ---------------------------------------------------
    
    COPY services/worker-service/app ./app
    
    # ---------------------------------------------------
    # Start Worker
    # ---------------------------------------------------
    
    CMD ["python", "app/worker.py"]