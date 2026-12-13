class Qubit:
    def __init__(self, index: int, state: int = 0):
        self._index = index
        self._state = 0
        self.setState(state)

    def index(self) -> int:
        return self._index

    def state(self) -> int:
        return self._state

    def setState(self, state: int):
        if state not in (0, 1):
            raise ValueError("Starea unui qubit trebuie să fie 0 sau 1")
        self._state = state
