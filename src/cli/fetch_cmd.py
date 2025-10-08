import typer
import logging
from pathlib import Path
from utils.logger import setup_logger
from utils.date_utils import parse_iso_date
from utils.file_utils import save_json
from services.coingecko import CoinGeckoClient
from transforms.coin_transform import extract_coin_data
from services.db_repository import PostgresRepository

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
        typer.echo(f"OK {output_file}")

        if store_db:
            repo = PostgresRepository()
            record = extract_coin_data(data, coin, d)
            repo.insert_coin_daily_data(record)
            repo.update_monthly_aggregates(coin, d)
            typer.echo(f"Registro insertado y agregados actualizados para {coin} ({d})")

    except Exception as exc:
        logging.exception("Fallo en fetch: %s", exc)
        raise typer.Exit(code=1)
