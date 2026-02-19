import pytest
from python_sample.app_input_parser import AppInputParser
from python_sample.domain.moon import Moon
from python_sample.domain.rover import Rover
from python_sample.domain.coordinate import Coordinate
from python_sample.domain.direction import Direction
from python_sample.domain.command import Command


class TestParseMoon:
    def test_parse_moon_with_single_digit_dimensions(self):
        parser = AppInputParser()
        result = parser.parse_moon("5 5")
        assert result.width == 5
        assert result.height == 5

    def test_parse_moon_with_multiple_digit_dimensions(self):
        parser = AppInputParser()
        result = parser.parse_moon("10 20")
        assert result.width == 10
        assert result.height == 20

    def test_parse_moon_with_extra_whitespace(self):
        parser = AppInputParser()
        result = parser.parse_moon("  8   12  ")
        assert result.width == 8
        assert result.height == 12

    def test_parse_moon_with_zero_dimensions(self):
        parser = AppInputParser()
        result = parser.parse_moon("0 0")
        assert result.width == 0
        assert result.height == 0


class TestParseRover:
    def test_parse_rover_facing_north(self):
        parser = AppInputParser()
        moon = Moon(5, 5)
        result = parser.parse_rover("1 2 N", moon)
        assert result.coordinate == Coordinate(1, 2)
        assert result.direction == Direction.NORTH
        assert result.moon == moon

    def test_parse_rover_facing_east(self):
        parser = AppInputParser()
        moon = Moon(5, 5)
        result = parser.parse_rover("3 3 E", moon)
        assert result.coordinate == Coordinate(3, 3)
        assert result.direction == Direction.EAST
        assert result.moon == moon

    def test_parse_rover_facing_south(self):
        parser = AppInputParser()
        moon = Moon(5, 5)
        result = parser.parse_rover("0 0 S", moon)
        assert result.coordinate == Coordinate(0, 0)
        assert result.direction == Direction.SOUTH
        assert result.moon == moon

    def test_parse_rover_facing_west(self):
        parser = AppInputParser()
        moon = Moon(5, 5)
        result = parser.parse_rover("4 4 W", moon)
        assert result.coordinate == Coordinate(4, 4)
        assert result.direction == Direction.WEST
        assert result.moon == moon

    def test_parse_rover_with_extra_whitespace(self):
        parser = AppInputParser()
        moon = Moon(5, 5)
        result = parser.parse_rover("  2   3   N  ", moon)
        assert result.coordinate == Coordinate(2, 3)
        assert result.direction == Direction.NORTH


class TestParseCommands:
    def test_parse_commands_single_forward(self):
        parser = AppInputParser()
        result = parser.parse_commands("F")
        assert [Command.FORWARD] == result

    def test_parse_commands_single_turn_left(self):
        parser = AppInputParser()
        result = parser.parse_commands("L")
        assert [Command.TURN_LEFT] == result

    def test_parse_commands_single_turn_right(self):
        parser = AppInputParser()
        result = parser.parse_commands("R")
        assert [Command.TURN_RIGHT] == result

    def test_parse_commands_multiple_commands(self):
        parser = AppInputParser()
        result = parser.parse_commands("FFLRFF")
        assert [Command.FORWARD, Command.FORWARD, Command.TURN_LEFT, Command.TURN_RIGHT, Command.FORWARD, Command.FORWARD] == result

    def test_parse_commands_with_whitespace(self):
        parser = AppInputParser()
        result = parser.parse_commands("  FLR  ")
        assert [Command.FORWARD, Command.TURN_LEFT, Command.TURN_RIGHT] == result

    def test_parse_commands_empty_string(self):
        parser = AppInputParser()
        result = parser.parse_commands("")
        assert [] == result
