# Dockerfile
FROM python:3.12-slim

# Install dependencies
RUN apt-get update && apt-get install -y \
    nodejs \
    npm \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Update to latest npm
RUN npm install -g npm@latest

# Copy and install your Python dependencies
WORKDIR /app
COPY . /app

RUN pip install -r requirements.txt
