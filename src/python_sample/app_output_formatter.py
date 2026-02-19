from python_sample.domain.direction import Direction
from python_sample.domain.rover import Rover


class AppOutputFormatter:
    def format(self, rover: Rover) -> str:
        return f"{rover.coordinate.x}, {rover.coordinate.y})  {self._format_direction(rover.direction)}"

    def _format_direction(self, direction: Direction) -> str:
        if direction == Direction.NORTH:
            return "N"
        elif direction == Direction.SOUTH:
            return "S"
        elif direction == Direction.EAST:
            return "E"
        elif direction == Direction.WEST:
            return "W"
        raise ValueError(
            f"Invalid direction: {direction}"
        )