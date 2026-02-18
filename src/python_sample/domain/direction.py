from enum import Enum


class Direction(Enum):
    NORTH = "N"
    EAST = "E"
    SOUTH = "S"
    WEST = "W"

    def next_clockwise(self):
        directions = list(Direction)
        current_index = directions.index(self)
        next_index = (current_index + 1) % len(directions)
        return directions[next_index]

    def prev_clockwise(self):
        directions = list(Direction)
        current_index = directions.index(self)
        prev_index = (current_index - 1) % len(directions)
        return directions[prev_index]
