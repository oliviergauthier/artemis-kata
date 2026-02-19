import pytest
from pathlib import Path
from python_sample.app_input_reader import AppInputReader
from python_sample.app_input_parser import AppInputParser
from python_sample.domain.moon import Moon
from python_sample.domain.rover import Rover
from python_sample.domain.coordinate import Coordinate
from python_sample.domain.direction import Direction
from python_sample.domain.command import Command


class TestAppInputReaderContextManager:
    def test_enter_opens_file(self, tmp_path):
        test_file = tmp_path / "test_input.txt"
        test_file.write_text("5 5\n")
        parser = AppInputParser()
        reader = AppInputReader(test_file, parser)
        with reader as r:
            assert r.has_next()

    def test_exit_closes_file(self, tmp_path):
        test_file = tmp_path / "test_input.txt"
        test_file.write_text("5 5\n")
        parser = AppInputParser()
        reader = AppInputReader(test_file, parser)
        with reader:
            pass
        assert reader._file.closed


class TestHasNext:
    def test_has_next_with_content(self, tmp_path):
        test_file = tmp_path / "test_input.txt"
        test_file.write_text("5 5\n")
        parser = AppInputParser()
        with AppInputReader(test_file, parser) as reader:
            assert reader.has_next()

    def test_has_next_with_multiple_lines(self, tmp_path):
        test_file = tmp_path / "test_input.txt"
        test_file.write_text("5 5\n1 2 N\n")
        parser = AppInputParser()
        with AppInputReader(test_file, parser) as reader:
            assert reader.has_next()
            reader.read_line()
            assert reader.has_next()

    def test_has_next_at_end_of_file(self, tmp_path):
        test_file = tmp_path / "test_input.txt"
        test_file.write_text("5 5\n")
        parser = AppInputParser()
        with AppInputReader(test_file, parser) as reader:
            reader.read_line()
            assert not reader.has_next()

    def test_has_next_with_empty_file(self, tmp_path):
        test_file = tmp_path / "test_input.txt"
        test_file.write_text("")
        parser = AppInputParser()
        with AppInputReader(test_file, parser) as reader:
            assert not reader.has_next()


class TestReadLine:
    def test_read_line_returns_first_line(self, tmp_path):
        test_file = tmp_path / "test_input.txt"
        test_file.write_text("5 5\n")
        parser = AppInputParser()
        with AppInputReader(test_file, parser) as reader:
            assert "5 5\n" == reader.read_line()

    def test_read_line_advances_to_next_line(self, tmp_path):
        test_file = tmp_path / "test_input.txt"
        test_file.write_text("5 5\n1 2 N\n")
        parser = AppInputParser()
        with AppInputReader(test_file, parser) as reader:
            reader.read_line()
            assert "1 2 N\n" == reader.read_line()

    def test_read_line_multiple_times(self, tmp_path):
        test_file = tmp_path / "test_input.txt"
        test_file.write_text("5 5\n1 2 N\nFLRFF\n")
        parser = AppInputParser()
        with AppInputReader(test_file, parser) as reader:
            assert "5 5\n" == reader.read_line()
            assert "1 2 N\n" == reader.read_line()
            assert "FLRFF\n" == reader.read_line()


class TestReadMoon:
    def test_read_moon_parses_correctly(self, tmp_path):
        test_file = tmp_path / "test_input.txt"
        test_file.write_text("5 5\n")
        parser = AppInputParser()
        with AppInputReader(test_file, parser) as reader:
            moon = reader.read_moon()
            assert moon.width == 5
            assert moon.height == 5

    def test_read_moon_with_different_dimensions(self, tmp_path):
        test_file = tmp_path / "test_input.txt"
        test_file.write_text("10 20\n")
        parser = AppInputParser()
        with AppInputReader(test_file, parser) as reader:
            moon = reader.read_moon()
            assert moon.width == 10
            assert moon.height == 20

    def test_read_moon_advances_line(self, tmp_path):
        test_file = tmp_path / "test_input.txt"
        test_file.write_text("5 5\n1 2 N\n")
        parser = AppInputParser()
        with AppInputReader(test_file, parser) as reader:
            reader.read_moon()
            assert "1 2 N\n" == reader.read_line()


class TestReadRover:
    def test_read_rover_parses_correctly(self, tmp_path):
        test_file = tmp_path / "test_input.txt"
        test_file.write_text("1 2 N\n")
        parser = AppInputParser()
        moon = Moon(5, 5)
        with AppInputReader(test_file, parser) as reader:
            rover = reader.read_rover(moon)
            assert rover.coordinate == Coordinate(1, 2)
            assert rover.direction == Direction.NORTH
            assert rover.moon == moon

    def test_read_rover_with_different_position(self, tmp_path):
        test_file = tmp_path / "test_input.txt"
        test_file.write_text("3 4 E\n")
        parser = AppInputParser()
        moon = Moon(5, 5)
        with AppInputReader(test_file, parser) as reader:
            rover = reader.read_rover(moon)
            assert rover.coordinate == Coordinate(3, 4)
            assert rover.direction == Direction.EAST
            assert rover.moon == moon

    def test_read_rover_advances_line(self, tmp_path):
        test_file = tmp_path / "test_input.txt"
        test_file.write_text("1 2 N\nFLRFF\n")
        parser = AppInputParser()
        moon = Moon(5, 5)
        with AppInputReader(test_file, parser) as reader:
            reader.read_rover(moon)
            assert "FLRFF\n" == reader.read_line()


class TestReadCommands:
    def test_read_commands_parses_correctly(self, tmp_path):
        test_file = tmp_path / "test_input.txt"
        test_file.write_text("FLRFF\n")
        parser = AppInputParser()
        with AppInputReader(test_file, parser) as reader:
            commands = reader.read_commands()
            assert [Command.FORWARD, Command.TURN_LEFT, Command.TURN_RIGHT, Command.FORWARD, Command.FORWARD] == commands

    def test_read_commands_with_single_command(self, tmp_path):
        test_file = tmp_path / "test_input.txt"
        test_file.write_text("F\n")
        parser = AppInputParser()
        with AppInputReader(test_file, parser) as reader:
            commands = reader.read_commands()
            assert [Command.FORWARD] == commands

    def test_read_commands_advances_line(self, tmp_path):
        test_file = tmp_path / "test_input.txt"
        test_file.write_text("FLRFF\n1 2 N\n")
        parser = AppInputParser()
        with AppInputReader(test_file, parser) as reader:
            reader.read_commands()
            assert "1 2 N\n" == reader.read_line()


class TestIntegration:
    def test_read_complete_input_sequence(self, tmp_path):
        test_file = tmp_path / "test_input.txt"
        test_file.write_text("5 5\n1 2 N\nFLRFF\n")
        parser = AppInputParser()
        with AppInputReader(test_file, parser) as reader:
            moon = reader.read_moon()
            rover = reader.read_rover(moon)
            commands = reader.read_commands()
            assert moon.width == 5
            assert moon.height == 5
            assert rover.coordinate == Coordinate(1, 2)
            assert rover.direction == Direction.NORTH
            assert [Command.FORWARD, Command.TURN_LEFT, Command.TURN_RIGHT, Command.FORWARD, Command.FORWARD] == commands

    def test_read_multiple_rovers_sequence(self, tmp_path):
        test_file = tmp_path / "test_input.txt"
        test_file.write_text("5 5\n1 2 N\nFLRFF\n3 3 E\nFFRFF\n")
        parser = AppInputParser()
        with AppInputReader(test_file, parser) as reader:
            moon = reader.read_moon()
            rover1 = reader.read_rover(moon)
            commands1 = reader.read_commands()
            rover2 = reader.read_rover(moon)
            commands2 = reader.read_commands()
            assert rover1.coordinate == Coordinate(1, 2)
            assert rover1.direction == Direction.NORTH
            assert [Command.FORWARD, Command.TURN_LEFT, Command.TURN_RIGHT, Command.FORWARD, Command.FORWARD] == commands1
            assert rover2.coordinate == Coordinate(3, 3)
            assert rover2.direction == Direction.EAST
            assert [Command.FORWARD, Command.FORWARD, Command.TURN_RIGHT, Command.FORWARD, Command.FORWARD] == commands2
