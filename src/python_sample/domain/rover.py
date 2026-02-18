from python_sample.domain.command import Command
from python_sample.domain.coordinates import Coordinates
from python_sample.domain.direction import Direction
from python_sample.domain.moon import Moon


class Rover:

    _coordinate: Coordinates
    _direction: Direction
    _moon: Moon

    def __init__(self, coordinate: Coordinates, direction: Direction, moon: Moon):
        self._coordinate = coordinate
        self._direction = direction
        self._moon = moon

    def handle(self, command : Command):
        if command == Command.MOVE:
            next_coordinate = self._coordinate.next(self._direction)
            if self._moon.contains(next_coordinate):
                self._coordinate = next_coordinate
        elif command == Command.TURN_LEFT:
            self._direction = self._direction.prev_clockwise()
        elif command == Command.TURN_RIGHT:
            self._direction = self._direction.next_clockwise()
        else:
            raise ValueError(f"Invalid command: {command}")
