from datetime import date
import typer


def parse_iso_date(iso_str: str) -> date:
    """Valida y parsea YYYY-MM-DD a datetime.date."""
    try:
        return date.fromisoformat(iso_str)
    except ValueError as exc:
        raise typer.BadParameter("La fecha debe tener formato ISO YYYY-MM-DD, ej: 2017-12-30") from exc


def to_dd_mm_yyyy(d: date) -> str:
    """Convierte date a dd-mm-yyyy (formato que exige CoinGecko history endpoint)."""
    return d.strftime("%d-%m-%Y")