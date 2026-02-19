from python_sample.domain.rover import Rover
from python_sample.domain.command import Command
from python_sample.domain.coordinates import Coordinates
from python_sample.domain.direction import Direction
from python_sample.domain.moon import Moon


class TestRoverHandle:
    def test_handle_move_north_within_bounds(self):
        moon = Moon(10, 10)
        rover = Rover(Coordinates(5, 5), Direction.NORTH, moon)
        rover.execute(Command.FORWARD)
        assert Coordinates(5, 6) == rover.coordinate

    def test_handle_move_south_within_bounds(self):
        moon = Moon(10, 10)
        rover = Rover(Coordinates(5, 5), Direction.SOUTH, moon)
        rover.execute(Command.FORWARD)
        assert Coordinates(5, 4) == rover.coordinate

    def test_handle_move_east_within_bounds(self):
        moon = Moon(10, 10)
        rover = Rover(Coordinates(5, 5), Direction.EAST, moon)
        rover.execute(Command.FORWARD)
        assert Coordinates(6, 5) == rover.coordinate

    def test_handle_move_west_within_bounds(self):
        moon = Moon(10, 10)
        rover = Rover(Coordinates(5, 5), Direction.WEST, moon)
        rover.execute(Command.FORWARD)
        assert Coordinates(4, 5) == rover.coordinate

    def test_handle_move_at_north_boundary_stays_in_place(self):
        moon = Moon(10, 10)
        rover = Rover(Coordinates(5, 10), Direction.NORTH, moon)
        rover.execute(Command.FORWARD)
        assert Coordinates(5, 10) == rover.coordinate

    def test_handle_move_at_south_boundary_stays_in_place(self):
        moon = Moon(10, 10)
        rover = Rover(Coordinates(5, 0), Direction.SOUTH, moon)
        rover.execute(Command.FORWARD)
        assert Coordinates(5, 0) == rover.coordinate

    def test_handle_move_at_east_boundary_stays_in_place(self):
        moon = Moon(10, 10)
        rover = Rover(Coordinates(10, 5), Direction.EAST, moon)
        rover.execute(Command.FORWARD)
        assert Coordinates(10, 5) == rover.coordinate

    def test_handle_move_at_west_boundary_stays_in_place(self):
        moon = Moon(10, 10)
        rover = Rover(Coordinates(0, 5), Direction.WEST, moon)
        rover.execute(Command.FORWARD)
        assert Coordinates(0, 5) == rover.coordinate

    def test_handle_turn_left_from_north(self):
        moon = Moon(10, 10)
        rover = Rover(Coordinates(5, 5), Direction.NORTH, moon)
        rover.execute(Command.TURN_LEFT)
        assert Direction.WEST == rover.direction

    def test_handle_turn_left_from_west(self):
        moon = Moon(10, 10)
        rover = Rover(Coordinates(5, 5), Direction.WEST, moon)
        rover.execute(Command.TURN_LEFT)
        assert Direction.SOUTH == rover.direction

    def test_handle_turn_left_from_south(self):
        moon = Moon(10, 10)
        rover = Rover(Coordinates(5, 5), Direction.SOUTH, moon)
        rover.execute(Command.TURN_LEFT)
        assert Direction.EAST == rover.direction

    def test_handle_turn_left_from_east(self):
        moon = Moon(10, 10)
        rover = Rover(Coordinates(5, 5), Direction.EAST, moon)
        rover.execute(Command.TURN_LEFT)
        assert Direction.NORTH == rover.direction

    def test_handle_turn_right_from_north(self):
        moon = Moon(10, 10)
        rover = Rover(Coordinates(5, 5), Direction.NORTH, moon)
        rover.execute(Command.TURN_RIGHT)
        assert Direction.EAST == rover.direction

    def test_handle_turn_right_from_south(self):
        moon = Moon(10, 10)
        rover = Rover(Coordinates(5, 5), Direction.SOUTH, moon)
        rover.execute(Command.TURN_RIGHT)
        assert Direction.WEST == rover.direction

    def test_handle_turn_right_from_east(self):
        moon = Moon(10, 10)
        rover = Rover(Coordinates(5, 5), Direction.EAST, moon)
        rover.execute(Command.TURN_RIGHT)
        assert Direction.SOUTH == rover.direction

    def test_handle_turn_right_from_west(self):
        moon = Moon(10, 10)
        rover = Rover(Coordinates(5, 5), Direction.WEST, moon)
        rover.execute(Command.TURN_RIGHT)
        assert Direction.NORTH == rover.direction

    def test_handle_turn_left_does_not_change_position(self):
        moon = Moon(10, 10)
        rover = Rover(Coordinates(5, 5), Direction.NORTH, moon)
        rover.execute(Command.TURN_LEFT)
        assert Coordinates(5, 5) == rover.coordinate

    def test_handle_turn_right_does_not_change_position(self):
        moon = Moon(10, 10)
        rover = Rover(Coordinates(5, 5), Direction.NORTH, moon)
        rover.execute(Command.TURN_RIGHT)
        assert Coordinates(5, 5) == rover.coordinate
