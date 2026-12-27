FROM python:3.11-slim
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    DATA_PATH=/app/practice-data.csv \
    APP_ENV=demo
WORKDIR /app
RUN groupadd -r appgroup && useradd -r -g appgroup -d /app -s /sbin/nologin appuser
COPY practice-data.csv ./
COPY scripts ./scripts
RUN chown -R appuser:appgroup /app
USER appuser
CMD ["python", "scripts/validate_data.py"]
