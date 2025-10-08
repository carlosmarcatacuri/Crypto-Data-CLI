import json
import logging
from datetime import date

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


class CoinGeckoClient:
    """
    Cliente para interactuar con la API gratuita de CoinGecko (endpoint /coins/{id}/history).
    Maneja la sesión HTTP, autenticación y descarga de datos.
    """

    BASE_URL = "https://api.coingecko.com/api/v3"

    def __init__(self, retries: int = 3, backoff: float = 0.5, timeout: int = 30):
        self.session = self._build_http_session(retries, backoff, timeout)

    def _build_http_session(self, retries: int, backoff: float, timeout: int) -> requests.Session:
        """Configura la sesión HTTP con retry/backoff."""
        sess = requests.Session()
        retry_cfg = Retry(
            total=retries,
            backoff_factor=backoff,
            status_forcelist=(429, 500, 502, 503, 504),
            allowed_methods=frozenset(["GET"]),
            raise_on_status=False,
        )
        adapter = HTTPAdapter(max_retries=retry_cfg)
        sess.mount("https://", adapter)
        sess.mount("http://", adapter)

        # Inyecta timeout por defecto
        def _timeouted_request(request_func, default_timeout):
            def wrapper(method, url, **kwargs):
                kwargs.setdefault("timeout", default_timeout)
                return request_func(method, url, **kwargs)
            return wrapper

        sess.request = _timeouted_request(sess.request, timeout)
        return sess

    def _to_dd_mm_yyyy(self, d: date) -> str:
        """Convierte una fecha a dd-mm-yyyy (requerido por CoinGecko)."""
        return d.strftime("%d-%m-%Y")

    def fetch_history(self, coin: str, target_date: date) -> dict:
        """
        Llama a /coins/{id}/history?date=dd-mm-yyyy y devuelve la respuesta JSON.
        """
        ddmmyyyy = self._to_dd_mm_yyyy(target_date)
        url = f"{self.BASE_URL}/coins/{coin}/history"

        logging.info(f"Llamando CoinGecko API: {coin=} {target_date.isoformat()} ({ddmmyyyy=})")
        resp = self.session.get(url, params={"date": ddmmyyyy})

        if resp.status_code >= 400:
            raise RuntimeError(f"Error HTTP {resp.status_code}: {resp.text[:200]}")

        try:
            data = resp.json()
        except json.JSONDecodeError as exc:
            raise RuntimeError("Respuesta no es JSON válida") from exc

        return data