# src/transforms/coin_transform.py
from datetime import date

def extract_coin_data(raw_json: dict, coin_id: str, target_date: date) -> dict:
    """
    Transforma la respuesta de CoinGecko en un dict listo para insertar en PostgreSQL.
    """
    market_data = raw_json.get("market_data", {})
    current_price = market_data.get("current_price", {}).get("usd")

    record = {
        "coin_id": coin_id,
        "date": target_date,
        "price_usd": current_price,
        "raw_json": raw_json
    }
    return record
