from typing import Dict, List, Optional, Tuple

from .matrix import Matrix


class SimulationResult:
    def __init__(self, state: Matrix, probabilities: Dict[str, float], ancillaCount: int = 0,
                 measurements: Optional[Dict[str, float]] = None,
                 joint: Optional[List[Tuple[str, str, float]]] = None):
        self._state = state
        self._probabilities = dict(probabilities)
        self._ancillaCount = ancillaCount
        self._measurements = dict(measurements or {})
        self._joint = list(joint or [])

    def state(self) -> Matrix:
        return self._state

    def ancillaCount(self) -> int:
        return self._ancillaCount

    def probabilities(self) -> Dict[str, float]:
        return dict(self._probabilities)

    def measurementProbabilities(self) -> Dict[str, float]:
        return dict(self._measurements)

    def jointProbabilities(self) -> List[Tuple[str, str, float]]:
        return list(self._joint)
