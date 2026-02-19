import re

from python_sample.domain.command import Command
from python_sample.domain.coordinates import Coordinates
from python_sample.domain.direction import Direction
from python_sample.domain.moon import Moon
from python_sample.domain.rover import Rover


class AppInputParser:

    def parse_moon(self, line: str) -> Moon:
        print(f"Parsing moon: {line}")
        parts = re.split(r'\s+', line.strip())
        width = int(parts[0])
        height = int(parts[1])
        return Moon(width, height)

    def parse_rover(self, line:str, moon: Moon) -> Rover:
        print(f"Parsing rover: {line}")
        parts = re.split(r'\s+', line.strip())
        x = int(parts[0])
        y = int(parts[1])
        direction = Direction(parts[2])
        return Rover(Coordinates(x, y), direction, moon)

    def parse_commands(self, line: str) -> list[Command]:
        print(f"Parsing commands: {line}")
        return [Command(c) for c in line.strip()]