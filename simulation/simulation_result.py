from typing import Dict, Optional

from .matrix import Matrix


class SimulationResult:
    def __init__(self, state: Optional[Matrix], probabilities: Dict[str, float]):
        self._state = state  # None: stare nesigura
        self._probabilities = dict(probabilities)

    def state(self) -> Optional[Matrix]:
        return self._state

    def probabilities(self) -> Dict[str, float]:
        return dict(self._probabilities)
