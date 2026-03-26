FROM python:3.10-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

RUN apt-get update \
    && apt-get install -y --no-install-recommends gcc libpq-dev \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt /app/
RUN pip install --upgrade pip && pip install -r requirements.txt

COPY . /app/

# Prepare static directory and application user
RUN mkdir -p /app/staticfiles \
    && adduser --disabled-password --gecos '' appuser || true \
    && chown -R appuser:appuser /app/staticfiles /app

USER appuser

ENTRYPOINT ["/app/docker-entrypoint.sh"]
# Use gunicorn for better static serving with WhiteNoise
CMD ["gunicorn", "kittypassport.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "3"]
