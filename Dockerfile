FROM python:3.12.9-slim

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    libpq-dev gcc && \
    rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# ---------- App code ----------
# (cuando tengas código, se copiará aquí)
COPY . .

RUN ls -la /app

# ---------- Runtime env ----------
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

# ---------- Default command ----------
# seguro aunque aún no exista src/main.py
CMD ["python", "-V"]
