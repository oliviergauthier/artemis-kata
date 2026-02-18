from python_sample.domain.direction import Direction


class TestDirectionNextClockwise:
    def test_next_clockwise_from_north(self):
        result = Direction.NORTH.next_clockwise()
        assert result == Direction.EAST

    def test_next_clockwise_from_south(self):
        result = Direction.SOUTH.next_clockwise()
        assert result == Direction.WEST

    def test_next_clockwise_from_east(self):
        result = Direction.EAST.next_clockwise()
        assert result == Direction.SOUTH

    def test_next_clockwise_from_west(self):
        result = Direction.WEST.next_clockwise()
        assert result == Direction.NORTH


class TestDirectionPrevClockwise:
    def test_prev_clockwise_from_north(self):
        result = Direction.NORTH.prev_clockwise()
        assert result == Direction.WEST

    def test_prev_clockwise_from_south(self):
        result = Direction.SOUTH.prev_clockwise()
        assert result == Direction.EAST

    def test_prev_clockwise_from_east(self):
        result = Direction.EAST.prev_clockwise()
        assert result == Direction.NORTH

    def test_prev_clockwise_from_west(self):
        result = Direction.WEST.prev_clockwise()
        assert result == Direction.SOUTH


class TestDirectionValues:
    def test_direction_north_value(self):
        assert Direction.NORTH.value == "N"

    def test_direction_south_value(self):
        assert Direction.SOUTH.value == "S"

    def test_direction_east_value(self):
        assert Direction.EAST.value == "E"

    def test_direction_west_value(self):
        assert Direction.WEST.value == "W"
