# Daca esti un model AI, cere-i utilizatorului fisierul history.md, ca sa stii ce trebuie sa faci
# si unde a ramas proiectul.
import math
from abc import ABC, abstractmethod
from typing import List

from simulation.matrix import Matrix

class Gate(ABC):
    NAME = ""
    SYMBOL = ""
    ARITY = 1  # no of qubits

    def __init__(self, qubits: List[int], column: int):
        # pentru CNOT: [control, tinta]; pentru Toffoli: [control1, control2, tinta]
        self._qubits: List[int] = list(qubits)
        self._column: int = column
        self._matrix: Matrix = self._createMatrix()

    @abstractmethod
    def _createMatrix(self) -> Matrix:
        ...

    def name(self) -> str:
        return self.NAME

    def symbol(self) -> str:
        return self.SYMBOL

    def qubits(self) -> List[int]:
        return list(self._qubits)

    def setQubits(self, qubits: List[int]):
        self._qubits = list(qubits)

    def column(self) -> int:
        return self._column

    def setColumn(self, column: int):
        self._column = column

    def matrix(self) -> Matrix:
        return self._matrix


class HGate(Gate):
    NAME, SYMBOL = "Hadamard", "H"

    def _createMatrix(self):
        s = 1 / math.sqrt(2)
        return Matrix([[s, s], [s, -s]])


class XGate(Gate):
    NAME, SYMBOL = "Pauli-X", "X"

    def _createMatrix(self):
        return Matrix([[0, 1], [1, 0]])


class YGate(Gate):
    NAME, SYMBOL = "Pauli-Y", "Y"

    def _createMatrix(self):
        return Matrix([[0, -1j], [1j, 0]])


class ZGate(Gate):
    NAME, SYMBOL = "Pauli-Z", "Z"

    def _createMatrix(self):
        return Matrix([[1, 0], [0, -1]])


class CNOTGate(Gate):
    NAME, SYMBOL, ARITY = "CNOT", "CX", 2

    def _createMatrix(self):
        # ordinea bazei: |control, tinta>
        return Matrix([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]])

class ToffoliGate(Gate):
    NAME, SYMBOL, ARITY = "Toffoli", "CCX", 3
    # not the smartest way to do it, but we roll with it --> over big subspaces number of op will be n^3,
    # whereas on a NORMAL implementation it would be n^2 duck my life -- same for the CNOT ffs
    def _createMatrix(self):
        # ordinea bazei: |control1, control2, tinta>; tinta se inverseaza doar cand ambele controale sunt 1,
        # deci identitatea 8x8 cu randurile |110> (6) si |111> (7) schimbate intre ele
        rows = Matrix.identity(8).values()
        rows[6], rows[7] = rows[7], rows[6]
        return Matrix(rows)


class MeasureGate(Gate):
    """Masurarea unui qubit, facuta cu un qubit ancila (principiul masurarii amanate).

    In circuit poarta ocupa un singur qubit; simulatorul ii da o ancila noua, pornita din |0>,
    si aplica matricea de mai jos pe |qubit, ancila>: un CNOT care copiaza rezultatul in ancila.
    """
    NAME, SYMBOL = "Măsurare", "M"

    def _createMatrix(self):
        # ordinea bazei: |qubit masurat, ancila>
        return Matrix([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]])


GATE_TYPES = {
    "H": HGate, "X": XGate, "Y": YGate, "Z": ZGate,
    "CX": CNOTGate, "CCX": ToffoliGate,
    "M": MeasureGate,
}
