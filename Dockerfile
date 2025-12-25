FROM python:3.11-slim

WORKDIR /app

# System dependencies
RUN apt-get update && apt-get install -y \
    git \
    build-essential \
    libsndfile1 \
    ffmpeg \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Copy inference script
COPY xtts_v2.py .

# Prepare input/output directories
RUN mkdir -p /app/input /app/output

# Mount points for data and model cache
VOLUME ["/app/input", "/app/output", "/root/.local/share/tts"]
