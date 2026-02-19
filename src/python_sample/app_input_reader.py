from io import TextIOWrapper
from pathlib import Path

from python_sample.app_input_parser import AppInputParser
from python_sample.domain.command import Command
from python_sample.domain.moon import Moon
from python_sample.domain.rover import Rover


class AppInputReader:

    _path: Path
    _file: TextIOWrapper
    _current_line: str | None
    _parser: AppInputParser

    def __init__(self, path: Path, parser : AppInputParser):
        self._path = path
        self._parser = parser

    def __enter__(self):
        self._file = open(self._path, "r", encoding="utf-8")
        self._current_line = self._file.readline()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self._file.close()

    def has_next(self):
        return self._current_line and self._current_line != ""

    def read_line(self) -> str:
        if self._current_line is None:
            raise ValueError("File not opened")
        previous_line = self._current_line
        self._current_line = self._file.readline()
        return previous_line

    def read_moon(self) -> Moon:
        return self._parser.parse_moon(self.read_line())

    def read_rover(self, moon: Moon) -> Rover:
        return self._parser.parse_rover(self.read_line(), moon)

    def read_commands(self) -> list[Command]:
        return self._parser.parse_commands(self.read_line())