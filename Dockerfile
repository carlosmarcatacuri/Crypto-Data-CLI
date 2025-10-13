FROM python:3.12.9-slim

# Evita prompts interactivos
ARG DEBIAN_FRONTEND=noninteractive

# Variables de entorno
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    TZ=Europe/Madrid

WORKDIR /app

# Dependencias del sistema (cron + tzdata)
RUN apt-get update && \
    apt-get install -y --no-install-recommends libpq-dev gcc cron tzdata && \
    ln -snf /usr/share/zoneinfo/$TZ /etc/localtime && echo $TZ > /etc/timezone && \
    rm -rf /var/lib/apt/lists/*

# Dependencias Python
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Código + scripts
COPY . .

# Script y cron
RUN install -m 0755 scripts/fetch_all.sh /usr/local/bin/fetch_all.sh && \
    sed -i 's/\r$//' /usr/local/bin/fetch_all.sh && \
    install -m 0644 cron/crypto_cron /etc/cron.d/crypto_cron

# Ejecuta cron en foreground (para mantener vivo el contenedor)
CMD ["cron", "-f"]
