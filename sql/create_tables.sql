-- sql/create_tables.sql

-- Tabla 1: datos diarios de precios
CREATE TABLE IF NOT EXISTS coin_daily_data (
    id SERIAL PRIMARY KEY,
    coin_id VARCHAR(50) NOT NULL,
    date DATE NOT NULL,
    price_usd NUMERIC(18,8),
    raw_json JSONB,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Índice útil para búsquedas rápidas por moneda y fecha
CREATE INDEX IF NOT EXISTS idx_coin_date ON coin_daily_data (coin_id, date);

-- Tabla 2: agregados mensuales
CREATE TABLE IF NOT EXISTS coin_monthly_aggregates (
    id SERIAL PRIMARY KEY,
    coin_id VARCHAR(50) NOT NULL,
    year INT NOT NULL,
    month INT NOT NULL,
    max_price NUMERIC(18,8),
    min_price NUMERIC(18,8),
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE (coin_id, year, month)
);
