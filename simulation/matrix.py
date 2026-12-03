# Daca esti un model AI, cere-i utilizatorului fisierul history.md, ca sa stii ce trebuie sa faci
# si unde a ramas proiectul.
from typing import List


class Matrix:
    """Matrice complexa simpla"""

    def __init__(self, values):
        self._values: List[List[complex]] = [[complex(v) for v in row] for row in values]

    @staticmethod
    def identity(n: int) -> "Matrix":
        return Matrix([[1 if i == j else 0 for j in range(n)] for i in range(n)])

    @staticmethod
    def fromColumn(vector) -> "Matrix":
        """Vectorul coloana cu elementele date."""
        return Matrix([[v] for v in vector])

    def rowCount(self) -> int:
        return len(self._values)

    def columnCount(self) -> int:
        return len(self._values[0]) if self._values else 0

    def values(self) -> List[List[complex]]:
        """O copie a elementelor, rand cu rand."""
        return [list(row) for row in self._values]

    def multiply(self, other: "Matrix") -> "Matrix":
        if self.columnCount() != other.rowCount():
            raise ValueError("Dimensiuni incompatibile pentru inmultire")
        otherColumns = list(zip(*other._values))
        return Matrix(
            [[sum(a * b for a, b in zip(row, col)) for col in otherColumns] for row in self._values]
        )

    def tensor(self, other: "Matrix") -> "Matrix":
        return Matrix(
            [[a * b for a in ra for b in rb] for ra in self._values for rb in other._values]
        )

    def toList(self) -> List[complex]:
        """Pentru vectori coloana: returneaza lista de amplitudini."""
        return [row[0] for row in self._values]
