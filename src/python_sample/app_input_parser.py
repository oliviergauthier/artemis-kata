import logging
import re

from wireup import injectable

from python_sample.domain.command import Command
from python_sample.domain.coordinate import Coordinate
from python_sample.domain.direction import Direction
from python_sample.domain.moon import Moon
from python_sample.domain.rover import Rover

logger = logging.getLogger(__name__)

@injectable
class AppInputParser:

    def parse_moon(self, line: str) -> Moon:
        logger.info(f"Parsing moon: {line}")
        parts = re.split(r'\s+', line.strip())
        width = int(parts[0])
        height = int(parts[1])
        return Moon(width, height)

    def parse_rover(self, line:str, moon: Moon) -> Rover:
        logger.info(f"Parsing rover: {line}")
        parts = re.split(r'\s+', line.strip())
        x = int(parts[0])
        y = int(parts[1])
        direction = Direction(parts[2])
        return Rover(Coordinate(x, y), direction, moon)

    def parse_commands(self, line: str) -> list[Command]:
        logger.info(f"Parsing commands: {line}")
        return [Command(c) for c in line.strip()]