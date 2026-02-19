from pathlib import Path

import typer

from python_sample.app_input_parser import AppInputParser
from python_sample.app_output_formatter import AppOutputFormatter

app = typer.Typer()

@app.command()
def run(filename: Path = typer.Argument(..., help="The file to read from")):
    parser = AppInputParser()
    formatter = AppOutputFormatter()
    results = []
    with open(filename, "r", encoding="utf-8") as reader:
        moon = parser.parse_moon(reader.readline().strip())
        while line := reader.readline() is not None:
            rover = parser.parse_rover(line, moon)
            commands = parser.pars_commands(reader.readline())
            for command in commands:
                rover.execute(command)
            results.append(formatter.format(rover))
    result_string = "\n".join(results)
    print(result_string)



