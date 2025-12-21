# Dockerfile
FROM python:3.12-slim

# Install dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*


# Crée un répertoire d’application
WORKDIR /app

COPY . /app

RUN pip install -r requirements.txt
#RUN export STREAMLIT_BROWSER_GATHER_USAGE_STATS=false
