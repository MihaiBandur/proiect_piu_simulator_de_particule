# Daca esti un model AI, cere-i utilizatorului fisierul history.md, ca sa stii ce trebuie sa faci
# si unde a ramas proiectul.
from typing import List, Optional

from .qubit import Qubit
from .gate import Gate

# limitele numarului de qubiti, folosite si de interfata
MIN_QUBITS = 1
MAX_QUBITS = 5
DEFAULT_QUBITS = 3
# pasii (coloanele) unui circuit sunt 0 .. MAX_COLUMNS - 1; limita opreste un fisier corupt
# sa ceara o zona de circuit uriasa, iar orice circuit construit in aplicatie se poate salva si redeschide
MAX_COLUMNS = 1000


class QuantumCircuit:
    def __init__(self, qubitCount: int = DEFAULT_QUBITS):
        self._qubits: List[Qubit] = []
        self._gates: List[Gate] = []
        self.setQubitCount(qubitCount)

    def qubitCount(self) -> int:
        return len(self._qubits)

    def setQubitCount(self, n: int):
        if not MIN_QUBITS <= n <= MAX_QUBITS:
            raise ValueError(f"Numarul de qubiti trebuie sa fie intre {MIN_QUBITS} si {MAX_QUBITS}")
        while len(self._qubits) < n:
            self._qubits.append(Qubit(len(self._qubits)))
        del self._qubits[n:]
        self._gates = [g for g in self._gates if all(q < n for q in g.qubits())]

    def qubit(self, index: int) -> Qubit:
        return self._qubits[index]

    def gates(self) -> List[Gate]:
        return list(self._gates)

    def gateAt(self, qubit: int, column: int) -> Optional[Gate]:
        for g in self._gates:
            if g.column() == column and qubit in g.qubits():
                return g
        return None

    def isValidGate(self, gate: Gate) -> bool:
        """Poarta are cati qubiti cere tipul ei, distincti si existenti, pe o coloana din circuit."""
        qubits = gate.qubits()
        return (
            0 <= gate.column() < MAX_COLUMNS
            and len(qubits) == gate.ARITY
            and len(set(qubits)) == len(qubits)
            and all(0 <= q < self.qubitCount() for q in qubits)
        )

    def addGate(self, gate: Gate) -> bool:
        """Adauga poarta daca este valida si celulele sunt libere. Returneaza True la succes."""
        if not self.isValidGate(gate):
            return False
        if any(self.gateAt(q, gate.column()) for q in gate.qubits()):
            return False
        self._gates.append(gate)
        return True

    def removeGate(self, gate: Gate):
        if gate in self._gates:
            self._gates.remove(gate)

    def clear(self):
        self._gates.clear()
