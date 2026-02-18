
from python_sample.domain.coordinates import Coordinates
from python_sample.domain.direction import Direction


class TestCoordinatesNext:
    def test_next_north(self):
        coordinates = Coordinates(5, 10)
        result = coordinates.next(Direction.NORTH)
        assert result == Coordinates(5, 11)

    def test_next_south(self):
        coordinates = Coordinates(5, 10)
        result = coordinates.next(Direction.SOUTH)
        assert result == Coordinates(5, 9)

    def test_next_east(self):
        coordinates = Coordinates(5, 10)
        result = coordinates.next(Direction.EAST)
        assert result == Coordinates(6, 10)

    def test_next_west(self):
        coordinates = Coordinates(5, 10)
        result = coordinates.next(Direction.WEST)
        assert result == Coordinates(4, 10)

    def test_next_from_origin_north(self):
        coordinates = Coordinates(0, 0)
        result = coordinates.next(Direction.NORTH)
        assert result == Coordinates(0, 1)

    def test_next_from_origin_south(self):
        coordinates = Coordinates(0, 0)
        result = coordinates.next(Direction.SOUTH)
        assert result == Coordinates(0, -1)

    def test_next_from_origin_east(self):
        coordinates = Coordinates(0, 0)
        result = coordinates.next(Direction.EAST)
        assert result == Coordinates(1, 0)

    def test_next_from_origin_west(self):
        coordinates = Coordinates(0, 0)
        result = coordinates.next(Direction.WEST)
        assert result == Coordinates(-1, 0)

    def test_next_with_negative_coordinates(self):
        coordinates = Coordinates(-5, -10)
        result = coordinates.next(Direction.NORTH)
        assert result == Coordinates(-5, -9)

    def test_next_preserves_original_coordinates(self):
        coordinates = Coordinates(5, 10)
        coordinates.next(Direction.NORTH)
        assert coordinates == Coordinates(5, 10)
