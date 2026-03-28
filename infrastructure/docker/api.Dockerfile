# ---------------------------------------------------
# Base Image
# ---------------------------------------------------

    FROM python:3.11-slim

    # Prevent Python from writing pyc files
    ENV PYTHONDONTWRITEBYTECODE=1
    
    # Ensure logs are printed immediately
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
    # Install Python Dependencies
    # ---------------------------------------------------
    
    COPY services/api-service/requirements.txt .
    
    RUN pip install --no-cache-dir -r requirements.txt
    
    # ---------------------------------------------------
    # Copy Application Code
    # ---------------------------------------------------
    
    COPY services/api-service/app ./app
    
    # ---------------------------------------------------
    # Expose API Port
    # ---------------------------------------------------
    
    EXPOSE 8000
    
    # ---------------------------------------------------
    # Start FastAPI Server
    # ---------------------------------------------------
    
    CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]