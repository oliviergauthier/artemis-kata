from python_sample.domain.direction import Direction


class Coordinates:

    x: int
    y: int

    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Coordinates(x={self.x}, y={self.y})"

    def __eq__(self, other):
        if isinstance(other, Coordinates):
            return self.x == other.x and self.y == other.y
        return False

    def next(self, direction: Direction):
        if direction == Direction.NORTH:
            return Coordinates(self.x, self.y + 1)
        elif direction == Direction.SOUTH:
            return Coordinates(self.x, self.y - 1)
        elif direction == Direction.EAST:
            return Coordinates(self.x + 1, self.y)
        elif direction == Direction.WEST:
            return Coordinates(self.x - 1, self.y)
        else:
            raise ValueError(f"Invalid direction: {direction}")
