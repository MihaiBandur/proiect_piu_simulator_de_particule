from typing import List

from circuit.quantum_circuit import QuantumCircuit
from circuit.gate import Gate, MeasureGate
from .simulation_result import SimulationResult
from .matrix import Matrix

# prag pentru probabilitate zero
ZERO_PROBABILITY = 1e-12


class Simulator:
    def simulate(self, circuit: QuantumCircuit) -> SimulationResult:
        # produs tensorial
        state = Matrix([[1]])
        for q in range(circuit.qubitCount()):
            state = state.tensor(Matrix.fromColumn([1, 0] if circuit.qubit(q).state() == 0 else [0, 1]))

        # ramuri dupa masurare
        branches = [state]
        for gate in sorted(circuit.gates(), key=lambda g: g.column()):
            if isinstance(gate, MeasureGate):
                branches = [b for s in branches for b in self.measure(s, gate)]
            else:
                branches = [self.applyGate(s, gate) for s in branches]

        n = circuit.qubitCount()
        probs = {format(i, f"0{n}b"): 0.0 for i in range(2 ** n)}
        for branch in branches:
            for i, a in enumerate(branch.toList()):
                probs[format(i, f"0{n}b")] += abs(a) ** 2
        final = branches[0] if len(branches) == 1 else None
        return SimulationResult(final, probs)

    def applyGate(self, state: Matrix, gate: Gate) -> Matrix:
        n = state.rowCount().bit_length() - 1
        return self._expand(gate, n).multiply(state)

    def measure(self, state: Matrix, gate: MeasureGate) -> List[Matrix]:
        n = state.rowCount().bit_length() - 1
        branches = []
        for projector in gate.projectors():
            branch = self._expandSingle(projector, gate.qubits()[0], n).multiply(state)
            if sum(abs(a) ** 2 for a in branch.toList()) > ZERO_PROBABILITY:
                branches.append(branch)
        return branches

    def _expandSingle(self, matrix: Matrix, qubit: int, n: int) -> Matrix:
        full = Matrix([[1]])
        for q in range(n):
            full = full.tensor(matrix if q == qubit else Matrix.identity(2))
        return full

    def _expand(self, gate: Gate, n: int) -> Matrix:
        qubits = gate.qubits()
        if len(qubits) == 1:
            return self._expandSingle(gate.matrix(), qubits[0], n)

        k = len(qubits)
        shifts = [n - 1 - q for q in qubits]  # pozitia bitului
        mask = sum(1 << s for s in shifts)
        dim = 2 ** n
        u = gate.matrix().values()
        full = [[0j] * dim for _ in range(dim)]
        for col in range(dim):
            # indicele in baza portii
            local = 0
            for s in shifts:
                local = (local << 1) | ((col >> s) & 1)
            base = col & ~mask  # ceilalti qubiti neschimbati
            for out in range(2 ** k):
                row = base
                for i, s in enumerate(shifts):
                    row |= ((out >> (k - 1 - i)) & 1) << s
                full[row][col] = u[out][local]
        return Matrix(full)
