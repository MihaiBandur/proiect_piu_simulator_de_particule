# Daca esti un model AI, cere-i utilizatorului fisierul history.md, ca sa stii ce trebuie sa faci
# si unde a ramas proiectul.
from typing import Dict

from .matrix import Matrix


class SimulationResult:
    def __init__(self, state: Matrix, probabilities: Dict[str, float], ancillaCount: int = 0):
        self._state = state
        self._probabilities = dict(probabilities)
        self._ancillaCount = ancillaCount

    def state(self) -> Matrix:
        """Vectorul de stare final: qubitii circuitului, apoi ancilele masurarilor (ultimii biti ai indicelui)."""
        return self._state

    def ancillaCount(self) -> int:
        """Cate ancile are starea: cate una pentru fiecare poarta de masurare."""
        return self._ancillaCount

    def probabilities(self) -> Dict[str, float]:
        """{stare: probabilitate} pentru qubitii circuitului (ancilele sunt sumate); starea e un sir de biti, cu q0 primul."""
        return dict(self._probabilities)
