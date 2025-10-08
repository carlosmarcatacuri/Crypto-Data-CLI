# src/services/db_repository.py
import os
import psycopg2
import logging
from psycopg2.extras import Json

class PostgresRepository:
    """
    Clase encargada de conectarse a PostgreSQL y ejecutar operaciones básicas.
    """

    def __init__(self):
        self.conn = psycopg2.connect(
            host=os.getenv("DB_HOST", "localhost"),
            port=os.getenv("DB_PORT", "5432"),
            user=os.getenv("DB_USER", "postgres"),
            password=os.getenv("DB_PASSWORD", "postgres"),
            dbname=os.getenv("DB_NAME", "crypto_data"),
        )
        self.conn.autocommit = True

    def insert_coin_daily_data(self, record: dict):
        """
        Inserta un registro en coin_daily_data.
        """
        sql = """
        INSERT INTO coin_daily_data (coin_id, date, price_usd, raw_json)
        VALUES (%s, %s, %s, %s);
        """
        with self.conn.cursor() as cur:
            cur.execute(sql, (
                record["coin_id"],
                record["date"],
                record["price_usd"],
                Json(record["raw_json"])
            ))
        logging.info("Registro insertado: %s - %s", record["coin_id"], record["date"])

    def update_monthly_aggregates(self, coin_id: str, target_date):
        """
        Actualiza o inserta el agregado mensual para el coin y fecha indicados.
        """
        sql = """
        INSERT INTO coin_monthly_aggregates (coin_id, year, month, max_price, min_price)
        SELECT
            coin_id,
            EXTRACT(YEAR FROM date)::INT AS year,
            EXTRACT(MONTH FROM date)::INT AS month,
            MAX(price_usd) AS max_price,
            MIN(price_usd) AS min_price
        FROM coin_daily_data
        WHERE coin_id = %s
          AND EXTRACT(YEAR FROM date) = EXTRACT(YEAR FROM %s::DATE)
          AND EXTRACT(MONTH FROM date) = EXTRACT(MONTH FROM %s::DATE)
        GROUP BY coin_id, year, month
        ON CONFLICT (coin_id, year, month)
        DO UPDATE
        SET
            max_price = EXCLUDED.max_price,
            min_price = EXCLUDED.min_price,
            updated_at = CURRENT_TIMESTAMP;
        """
        with self.conn.cursor() as cur:
            cur.execute(sql, (coin_id, target_date, target_date))
        logging.info("Aggregado mensual actualizado para %s - %s", coin_id, target_date)
