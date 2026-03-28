# ---------------------------------------------------
# Base Python Image
# ---------------------------------------------------

    FROM python:3.11-slim

    # Prevent Python from writing pyc files
    ENV PYTHONDONTWRITEBYTECODE=1
    
    # Ensure logs appear immediately
    ENV PYTHONUNBUFFERED=1
    
    # ---------------------------------------------------
    # Set Working Directory
    # ---------------------------------------------------
    
    WORKDIR /app
    
    # ---------------------------------------------------
    # Install System Dependencies
    # ---------------------------------------------------
    
    RUN apt-get update && apt-get install -y \
        gcc \
        curl \
        build-essential \
        && rm -rf /var/lib/apt/lists/*
    
    # ---------------------------------------------------
    # Copy Requirements File
    # ---------------------------------------------------
    
    COPY services/model-gateway/requirements.txt .
    
    # ---------------------------------------------------
    # Install Python Dependencies
    # ---------------------------------------------------
    
    RUN pip install --no-cache-dir -r requirements.txt
    
    # ---------------------------------------------------
    # Copy Application Code
    # ---------------------------------------------------
    
    COPY services/model-gateway/app ./app
    
    # ---------------------------------------------------
    # Expose Gateway Port
    # ---------------------------------------------------
    
    EXPOSE 8000
    
    # ---------------------------------------------------
    # Start Model Gateway Service
    # ---------------------------------------------------
    
    CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]