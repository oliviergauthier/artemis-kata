import logging
from pathlib import Path

import typer

from python_sample.app import App
from python_sample.app_input_parser import AppInputParser
from python_sample.app_output_formatter import AppOutputFormatter

app = typer.Typer()

@app.command()
def run(filename: Path = typer.Argument(..., help="The file to read from")):
    logging.basicConfig(
        level=logging.WARN,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )

    application = App(AppInputParser(), AppOutputFormatter())
    result = application.run(filename)
    print(result)

if __name__ == "__main__":
    app()
