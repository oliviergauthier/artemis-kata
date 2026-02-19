from python_sample.domain.coordinates import Coordinates


class Moon:
    width: int
    height: int

    def __init__(self, width: int, height: int):
        self.width = width
        self.height = height

    def contains(self, coordinate: Coordinates):
        return 0 <= coordinate.x <= self.width and 0 <= coordinate.y <= self.height
