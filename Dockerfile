FROM ubuntu:latest
LABEL authors="minjaeyou"

ENTRYPOINT ["top", "-b"]
FROM python:3.11-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential ca-certificates tzdata \
 && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV PORT=8080
# If your entry file is main.py or the app is named differently, change app:app below.
CMD ["gunicorn", "app:app", "--bind", "0.0.0.0:8080", "--workers", "1", "--threads", "2"]
