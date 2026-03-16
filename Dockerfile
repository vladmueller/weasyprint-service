FROM python:3.12-slim

LABEL org.opencontainers.image.source=https://github.com/vladmueller/weasyprint-service

RUN apt-get update && apt-get install -y \
    libpango-1.0-0 \
    libpangoft2-1.0-0 \
    libharfbuzz0b \
    libharfbuzz-subset0 \
    libffi-dev \
    libjpeg-dev \
    libopenjp2-7-dev \
    fonts-dejavu-core \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .
COPY templates ./templates
COPY assets ./assets

CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8080"]
