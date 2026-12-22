
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Instala o curl e remove os arquivos temporários do apt.
RUN apt-get update \
    && apt-get install -y --no-install-recommends curl \
    && rm -rf /var/lib/apt/lists/*

# Cria usuário sem privilégios administrativos.
RUN groupadd --system --gid 1619 app1619 \
    && useradd --system --uid 1619 --gid 1619 app1619

# Instala a dependência da API.
RUN pip install --no-cache-dir Flask

COPY --chown=app1619:app1619 app.py .

EXPOSE 8080

USER app1619

CMD ["python", "app.py"]
