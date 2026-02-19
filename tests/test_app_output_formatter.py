import pytest
from python_sample.app_output_formatter import AppOutputFormatter
from python_sample.domain.rover import Rover
from python_sample.domain.coordinate import Coordinate
from python_sample.domain.direction import Direction
from python_sample.domain.moon import Moon


class TestFormat:
    def test_format_rover_facing_north(self):
        formatter = AppOutputFormatter()
        moon = Moon(5, 5)
        rover = Rover(Coordinate(1, 2), Direction.NORTH, moon)
        result = formatter.format(rover)
        assert result == "1 2 N"

    def test_format_rover_facing_east(self):
        formatter = AppOutputFormatter()
        moon = Moon(5, 5)
        rover = Rover(Coordinate(3, 3), Direction.EAST, moon)
        result = formatter.format(rover)
        assert result == "3 3 E"

    def test_format_rover_facing_south(self):
        formatter = AppOutputFormatter()
        moon = Moon(5, 5)
        rover = Rover(Coordinate(0, 0), Direction.SOUTH, moon)
        result = formatter.format(rover)
        assert result == "0 0 S"

    def test_format_rover_facing_west(self):
        formatter = AppOutputFormatter()
        moon = Moon(5, 5)
        rover = Rover(Coordinate(4, 4), Direction.WEST, moon)
        result = formatter.format(rover)
        assert result == "4 4 W"

    def test_format_rover_at_origin(self):
        formatter = AppOutputFormatter()
        moon = Moon(10, 10)
        rover = Rover(Coordinate(0, 0), Direction.NORTH, moon)
        result = formatter.format(rover)
        assert result == "0 0 N"

    def test_format_rover_at_large_coordinates(self):
        formatter = AppOutputFormatter()
        moon = Moon(100, 100)
        rover = Rover(Coordinate(99, 99), Direction.EAST, moon)
        result = formatter.format(rover)
        assert result == "99 99 E"
