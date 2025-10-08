# Imagen base ligera con Python 3.12.9
FROM python:3.12.9-slim

# Configuración del entorno de trabajo
WORKDIR /app

# Variables de entorno para comportamiento consistente
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1

# Instalación de dependencias del sistema
RUN apt-get update && \
    apt-get install -y --no-install-recommends libpq-dev gcc && \
    rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

# Instalar dependencias Python
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el resto del proyecto
COPY . .

ENTRYPOINT ["python", "src/main.py"]
