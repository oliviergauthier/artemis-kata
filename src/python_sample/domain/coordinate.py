from dataclasses import dataclass

from python_sample.domain.direction import Direction

@dataclass
class Coordinate:

    x: int
    y: int

    def next(self, direction: Direction):
        if direction == Direction.NORTH:
            return Coordinate(self.x, self.y + 1)
        elif direction == Direction.SOUTH:
            return Coordinate(self.x, self.y - 1)
        elif direction == Direction.EAST:
            return Coordinate(self.x + 1, self.y)
        elif direction == Direction.WEST:
            return Coordinate(self.x - 1, self.y)
        else:
            raise ValueError(f"Invalid direction: {direction}")
