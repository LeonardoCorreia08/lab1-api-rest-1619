FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Instala dependências; o container roda sem privilégios administrativos.
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt \
    && groupadd --system --gid 1619 app1619 \
    && useradd --system --uid 1619 --gid 1619 app1619 \
    && mkdir -p /data \
    && chown -R app1619:app1619 /app /data

COPY --chown=app1619:app1619 app.py consumer.py simulator.py ./
COPY --chown=app1619:app1619 pipeline ./pipeline

USER app1619
EXPOSE 8080

CMD ["gunicorn", "--bind", "0.0.0.0:8080", "--workers", "1", "app:app"]
