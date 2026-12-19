FROM python:3.12-slim-bookworm
WORKDIR /app
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
ARG SERVICE
RUN if [ "$SERVICE" = location ]; then apt-get update && apt-get install -y --no-install-recommends libgdal32 && rm -rf /var/lib/apt/lists/*; fi
COPY django/ .
COPY ${SERVICE}/ .
ENV SERVICE=$SERVICE
