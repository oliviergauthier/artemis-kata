from wireup import injectable

from python_sample.domain.direction import Direction
from python_sample.domain.rover import Rover


@injectable
class AppOutputFormatter:
    def format(self, rover: Rover) -> str:
        return f"{rover.coordinate.x} {rover.coordinate.y} {rover.direction.value}"
