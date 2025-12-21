# Dockerfile
FROM python:3.12-slim

# Install dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy and install your Python dependencies
WORKDIR /app
COPY . /app

RUN pip install -r requirements.txt
