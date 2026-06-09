FROM python:3.11-slim

LABEL maintainer="data-engineering@vestamarket.local"
LABEL project="vestamarket-kafka-kraft-dockerized"

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    curl \
    netcat-traditional \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --upgrade pip && pip install -r requirements.txt

COPY . .

RUN mkdir -p /app/data/bronze /app/data/silver /app/data/gold /app/logs

CMD ["python", "-m", "src.vestamarket.producer_ventas"]
