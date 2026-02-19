from wireup import injectable

from artemis.domain.rover import Rover


@injectable
class AppOutputFormatter:
    def format(self, rover: Rover) -> str:
        return f"{rover.coordinate.x} {rover.coordinate.y} {rover.direction.value}"
