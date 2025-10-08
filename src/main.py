from typer import Typer
from cli.fetch_cmd import fetch
from cli.version_cmd import version
from cli.health_cmd import healthcheck

app = Typer(add_completion=False, help="Crypto Data CLI (CoinGecko history downloader)")

app.command()(fetch)
app.command()(version)
app.command()(healthcheck)

if __name__ == "__main__":
    app()
