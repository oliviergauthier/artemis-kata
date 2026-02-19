
from python_sample.domain.coordinate import Coordinate
from python_sample.domain.direction import Direction


class TestCoordinateNext:
    def test_next_north(self):
        coordinates = Coordinate(5, 10)
        result = coordinates.next(Direction.NORTH)
        assert result == Coordinate(5, 11)

    def test_next_south(self):
        coordinates = Coordinate(5, 10)
        result = coordinates.next(Direction.SOUTH)
        assert result == Coordinate(5, 9)

    def test_next_east(self):
        coordinates = Coordinate(5, 10)
        result = coordinates.next(Direction.EAST)
        assert result == Coordinate(6, 10)

    def test_next_west(self):
        coordinates = Coordinate(5, 10)
        result = coordinates.next(Direction.WEST)
        assert result == Coordinate(4, 10)

    def test_next_from_origin_north(self):
        coordinates = Coordinate(0, 0)
        result = coordinates.next(Direction.NORTH)
        assert result == Coordinate(0, 1)

    def test_next_from_origin_south(self):
        coordinates = Coordinate(0, 0)
        result = coordinates.next(Direction.SOUTH)
        assert result == Coordinate(0, -1)

    def test_next_from_origin_east(self):
        coordinates = Coordinate(0, 0)
        result = coordinates.next(Direction.EAST)
        assert result == Coordinate(1, 0)

    def test_next_from_origin_west(self):
        coordinates = Coordinate(0, 0)
        result = coordinates.next(Direction.WEST)
        assert result == Coordinate(-1, 0)

    def test_next_with_negative_coordinates(self):
        coordinates = Coordinate(-5, -10)
        result = coordinates.next(Direction.NORTH)
        assert result == Coordinate(-5, -9)

    def test_next_preserves_original_coordinates(self):
        coordinates = Coordinate(5, 10)
        coordinates.next(Direction.NORTH)
        assert coordinates == Coordinate(5, 10)
