from typing import List

from circuit.quantum_circuit import QuantumCircuit
from circuit.gate import Gate, MeasureGate
from .simulation_result import SimulationResult
from .matrix import Matrix

# prag pentru probabilitate zero
ZERO_PROBABILITY = 1e-12


class Simulator:
    def simulate(self, circuit: QuantumCircuit) -> SimulationResult:
        n = circuit.qubitCount()
        gates = sorted(circuit.gates(), key=lambda g: (g.column(), g.qubits()))
        m = sum(isinstance(g, MeasureGate) for g in gates)

        # qubiti, apoi ancile in |0>
        state = Matrix([[1]])
        for q in range(n):
            state = state.tensor(Matrix.fromColumn([1, 0] if circuit.qubit(q).state() == 0 else [0, 1]))
        for _ in range(m):
            state = state.tensor(Matrix.fromColumn([1, 0]))

        ancilla = n
        for gate in gates:
            if isinstance(gate, MeasureGate):
                state = self.measure(state, gate, ancilla)
                ancilla += 1
            else:
                state = self.applyGate(state, gate)

        # indice = (qubiti << m) | ancile
        probs = {format(i, f"0{n}b"): 0.0 for i in range(2 ** n)}
        measured = {format(i, f"0{m}b"): 0.0 for i in range(2 ** m)} if m else {}
        joint = []
        for i, a in enumerate(state.toList()):
            p = abs(a) ** 2
            qubitBits = format(i >> m, f"0{n}b")
            ancillaBits = format(i & ((1 << m) - 1), f"0{m}b") if m else ""
            probs[qubitBits] += p
            if m:
                measured[ancillaBits] += p
            if p > ZERO_PROBABILITY:
                joint.append((qubitBits, ancillaBits, p))
        return SimulationResult(state, probs, m, measured, joint)

    def applyGate(self, state: Matrix, gate: Gate) -> Matrix:
        return self._apply(state, gate.matrix(), gate.qubits())

    def measure(self, state: Matrix, gate: MeasureGate, ancilla: int) -> Matrix:
        return self._apply(state, gate.matrix(), [gate.qubits()[0], ancilla])

    def _apply(self, state: Matrix, matrix: Matrix, qubits: List[int]) -> Matrix:
        amplitudes = state.toList()
        dim = len(amplitudes)
        n = dim.bit_length() - 1
        k = len(qubits)
        shifts = [n - 1 - q for q in qubits]  # pozitia bitului
        mask = sum(1 << s for s in shifts)
        # local -> biti in indice
        offsets = [
            sum(((local >> (k - 1 - i)) & 1) << s for i, s in enumerate(shifts)) for local in range(2 ** k)
        ]
        u = matrix.values()

        result = [0j] * dim
        for index, a in enumerate(amplitudes):
            if a == 0:
                continue
            local = 0
            for s in shifts:
                local = (local << 1) | ((index >> s) & 1)
            base = index & ~mask  # ceilalti qubiti neschimbati
            for out, offset in enumerate(offsets):
                coefficient = u[out][local]
                if coefficient:
                    result[base | offset] += coefficient * a
        return Matrix.fromColumn(result)
