import logging
from pathlib import Path

import typer

from python_sample.app_input_parser import AppInputParser
from python_sample.app_input_reader import AppInputReader
from python_sample.app_output_formatter import AppOutputFormatter

app = typer.Typer()

@app.command()
def run(filename: Path = typer.Argument(..., help="The file to read from")):
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )

    parser = AppInputParser()
    formatter = AppOutputFormatter()

    results = []
    with AppInputReader(filename, parser) as reader:
        moon = reader.read_moon()
        while reader.has_next():
            rover = reader.read_rover(moon)
            commands = reader.read_commands()
            for command in commands:
                rover.execute(command)
            results.append(formatter.format(rover))
    result_string = "\n".join(results)
    print(result_string)

if __name__ == "__main__":
    app()
