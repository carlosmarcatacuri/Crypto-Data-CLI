import typer
import platform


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
    