from pathlib import Path

from wireup import injectable

from python_sample.app_input_parser import AppInputParser
from python_sample.app_input_reader import AppInputReader
from python_sample.app_output_formatter import AppOutputFormatter

@injectable
class App:
    def __init__(self, parser: AppInputParser, formatter: AppOutputFormatter):
        self.parser = parser
        self.formatter = formatter

    def run(self, filename: Path) -> str:
        results = []
        with AppInputReader(filename, self.parser) as reader:
            moon = reader.read_moon()
            while reader.has_next():
                rover = reader.read_rover(moon)
                commands = reader.read_commands()
                for command in commands:
                    rover.execute(command)
                results.append(self.formatter.format(rover))
        return "\n".join(results)
