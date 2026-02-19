from python_sample.domain.coordinate import Coordinate


class Moon:
    width: int
    height: int

    def __init__(self, width: int, height: int):
        self.width = width
        self.height = height

    def contains(self, coordinate: Coordinate):
        return 0 <= coordinate.x <= self.width and 0 <= coordinate.y <= self.height
