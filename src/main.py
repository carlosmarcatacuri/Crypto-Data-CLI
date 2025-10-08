# src/main.py
from __future__ import annotations

import json
import logging
import os
from datetime import datetime, date
from pathlib import Path
from typing import Optional

import requests
import typer

from services.coingecko import CoinGeckoClient
from transforms.coin_transform import extract_coin_data
from services.db_repository import PostgresRepository

app = typer.Typer(add_completion=False, help="Crypto Data CLI (CoinGecko history downloader)")

# ----------------------------
# Configuración de logging
# ----------------------------
def setup_logger(level: str = "INFO") -> None:
    lvl = getattr(logging, level.upper(), logging.INFO)
    logging.basicConfig(
        level=lvl,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )
    logging.getLogger("urllib3").setLevel(logging.WARNING)


# ----------------------------
# Utilidades
# ----------------------------
def parse_iso_date(iso_str: str) -> date:
    """Valida y parsea YYYY-MM-DD a datetime.date."""
    try:
        return date.fromisoformat(iso_str)
    except ValueError as exc:
        raise typer.BadParameter("La fecha debe tener formato ISO YYYY-MM-DD, ej: 2017-12-30") from exc


def to_dd_mm_yyyy(d: date) -> str:
    """Convierte date a dd-mm-yyyy (formato que exige CoinGecko history endpoint)."""
    return d.strftime("%d-%m-%Y")


def ensure_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


# ----------------------------
# Core
# ----------------------------

def save_json(data: dict, out_file: Path) -> None:
    ensure_dir(out_file.parent)
    with out_file.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    logging.info("Archivo guardado: %s", out_file)


# ----------------------------
# CLI Commands
# ----------------------------
@app.command()
def fetch(
    coin: str = typer.Option(..., "--coin", "-c", help="Identificador del coin en CoinGecko, ej: bitcoin"),
    date_iso: str = typer.Option(..., "--date", "-d", help="Fecha ISO YYYY-MM-DD, ej: 2017-12-30"),
    out_dir: Path = typer.Option(
        Path("/data"),
        "--out-dir",
        "-o",
        help="Directorio de salida (montado como volumen). Por defecto /data",
        file_okay=False,
    ),
    store_db: bool = typer.Option(False, "--store-db", help="Si se pasa, carga el dato en PostgreSQL"),
    log_level: str = typer.Option("INFO", "--log-level", help="Nivel de logging: DEBUG, INFO, WARNING, ERROR"),
):
    """
    Descarga el histórico de una moneda para una fecha y lo guarda como JSON crudo.
    """
    setup_logger(log_level)
    d = parse_iso_date(date_iso)

    # Directorio destino: /data/raw/YYYY-MM-DD/
    output_dir = out_dir / "raw" / d.isoformat()
    output_file = output_dir / f"{coin}_{d.isoformat()}.json"

    try:
        client = CoinGeckoClient()
        data = client.fetch_history(coin=coin, target_date=d)
        save_json(data, output_file)
        typer.echo(f"OK ✅ {output_file}")

        if store_db:
            repo = PostgresRepository()
            record = extract_coin_data(data, coin, d)
            repo.insert_coin_daily_data(record)
            repo.update_monthly_aggregates(coin, d)
            typer.echo(f"Registro insertado y agregados actualizados para {coin} ({d})")

    except Exception as exc:
        logging.exception("Fallo en fetch: %s", exc)
        raise typer.Exit(code=1)


@app.command()
def version():
    """Muestra versión de Python y librerías clave (útil para soporte)."""
    import platform
    typer.echo(f"Python: {platform.python_version()}")
    try:
        import requests as _rq  # noqa
        import pandas as _pd  # noqa
        import sqlalchemy as _sa  # noqa
        typer.echo(f"requests={_rq.__version__} pandas={_pd.__version__} sqlalchemy={_sa.__version__}")
    except Exception:
        pass


@app.command()
def healthcheck():
    """Salida mínima para healthcheck en contenedor."""
    typer.echo("healthy")


# ----------------------------
# Entry point
# ----------------------------
if __name__ == "__main__":
    app()
