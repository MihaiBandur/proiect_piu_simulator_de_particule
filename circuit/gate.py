import math
from abc import ABC, abstractmethod
from typing import List

from simulation.matrix import Matrix

class Gate(ABC):
    NAME = ""
    SYMBOL = ""
    ARITY = 1  # numar de qubiti

    def __init__(self, qubits: List[int], column: int):
        # controale, apoi tinta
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
        # baza |control, tinta>
        return Matrix([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]])

class ToffoliGate(Gate):
    NAME, SYMBOL, ARITY = "Toffoli", "CCX", 3
    def _createMatrix(self):
        # schimba |110> cu |111>
        rows = Matrix.identity(8).values()
        rows[6], rows[7] = rows[7], rows[6]
        return Matrix(rows)


class MeasureGate(Gate):
    NAME, SYMBOL = "Măsurare", "M"

    def _createMatrix(self):
        # masurarea nu e unitara
        return None

    def projectors(self) -> List[Matrix]:
        return [Matrix([[1, 0], [0, 0]]), Matrix([[0, 0], [0, 1]])]


GATE_TYPES = {
    "H": HGate, "X": XGate, "Y": YGate, "Z": ZGate,
    "CX": CNOTGate, "CCX": ToffoliGate,
    "M": MeasureGate,
}
