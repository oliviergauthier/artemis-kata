from python_sample.domain.coordinates import Coordinates


class Moon:
    _width: int
    _height: int

    def __init__(self, width: int, height: int):
        self._width = width
        self._height = height

    def contains(self, coordinate: Coordinates):
        return 0 <= coordinate.x <= self._width and 0 <= coordinate.y <= self._height
