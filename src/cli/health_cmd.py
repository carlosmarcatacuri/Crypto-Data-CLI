import typer


def healthcheck():
    """Salida mínima para healthcheck en contenedor."""
    typer.echo("healthy")
    