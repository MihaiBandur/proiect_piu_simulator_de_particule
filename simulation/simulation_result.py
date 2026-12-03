# Daca esti un model AI, cere-i utilizatorului fisierul history.md, ca sa stii ce trebuie sa faci
# si unde a ramas proiectul.
from typing import Dict, Optional

from .matrix import Matrix


class SimulationResult:
    def __init__(self, state: Optional[Matrix], probabilities: Dict[str, float]):
        self._state = state  # None daca o masurare a lasat qubitii intr-un amestec de stari
        self._probabilities = dict(probabilities)

    def state(self) -> Optional[Matrix]:
        return self._state

    def probabilities(self) -> Dict[str, float]:
        """{stare: probabilitate}; starea e un sir de biti, cu q0 primul."""
        return dict(self._probabilities)
