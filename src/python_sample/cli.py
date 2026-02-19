import logging
from pathlib import Path

import typer
import wireup

import python_sample
from python_sample.app import App

app = typer.Typer()

@app.command()
def run(filename: Path = typer.Argument(..., help="The file to read from")):
    logging.basicConfig(
        level=logging.WARN,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )

    container = wireup.create_sync_container(
        injectables=[python_sample]
    )
    application = container.get(App)
    result = application.run(filename)
    print(result)

if __name__ == "__main__":
    app()
