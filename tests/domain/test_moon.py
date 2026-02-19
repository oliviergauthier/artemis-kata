from python_sample.domain.moon import Moon
from python_sample.domain.coordinate import Coordinate


class TestMoonContains:
    def test_contains_at_origin(self):
        moon = Moon(10, 10)
        result = moon.contains(Coordinate(0, 0))
        assert result is True

    def test_contains_at_max_width_and_height(self):
        moon = Moon(10, 10)
        result = moon.contains(Coordinate(10, 10))
        assert result is True

    def test_contains_within_bounds(self):
        moon = Moon(10, 10)
        result = moon.contains(Coordinate(5, 5))
        assert result is True

    def test_contains_outside_negative_x(self):
        moon = Moon(10, 10)
        result = moon.contains(Coordinate(-1, 5))
        assert result is False

    def test_contains_outside_negative_y(self):
        moon = Moon(10, 10)
        result = moon.contains(Coordinate(5, -1))
        assert result is False

    def test_contains_outside_exceeds_width(self):
        moon = Moon(10, 10)
        result = moon.contains(Coordinate(11, 5))
        assert result is False

    def test_contains_outside_exceeds_height(self):
        moon = Moon(10, 10)
        result = moon.contains(Coordinate(5, 11))
        assert result is False

    def test_contains_at_max_width_zero_height(self):
        moon = Moon(10, 10)
        result = moon.contains(Coordinate(10, 0))
        assert result is True

    def test_contains_at_zero_width_max_height(self):
        moon = Moon(10, 10)
        result = moon.contains(Coordinate(0, 10))
        assert result is True
