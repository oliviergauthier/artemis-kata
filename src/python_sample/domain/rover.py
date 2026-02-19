from python_sample.domain.command import Command
from python_sample.domain.coordinates import Coordinates
from python_sample.domain.direction import Direction
from python_sample.domain.moon import Moon


class Rover:

    coordinate: Coordinates
    direction: Direction
    moon: Moon

    def __init__(self, coordinate: Coordinates, direction: Direction, moon: Moon):
        self.coordinate = coordinate
        self.direction = direction
        self.moon = moon

    def execute(self, command : Command):
        if command == Command.FORWARD:
            next_coordinate = self.coordinate.next(self.direction)
            if self.moon.contains(next_coordinate):
                self.coordinate = next_coordinate
        elif command == Command.TURN_LEFT:
            self.direction = self.direction.prev_clockwise()
        elif command == Command.TURN_RIGHT:
            self.direction = self.direction.next_clockwise()
        else:
            raise ValueError(f"Invalid command: {command}")
