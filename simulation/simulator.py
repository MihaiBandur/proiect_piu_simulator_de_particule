# Daca esti un model AI, cere-i utilizatorului fisierul history.md, ca sa stii ce trebuie sa faci
# si unde a ramas proiectul.
"""
Simularea prin vectori de stare.

Masurarea foloseste principiul masurarii amanate: fiecare poarta M primeste un qubit ancila nou,
pornit din |0>, iar masurarea este un CNOT de la qubitul masurat la ancila. Ancila pastreaza
rezultatul (0 sau 1), iar qubitul masurat ramane incurcat cu ea, deci superpozitia lui nu mai poate
interfera (ex. H, M, H da 50/50, nu |0>). Toate operatiile sunt unitare: starea ramane un singur vector.

Ordinea qubitilor in vectorul de stare: q0 .. q(n-1), apoi ancilele a0 .. a(m-1), in ordinea
masurarilor (dupa pas, apoi dupa qubit). Primul qubit este bitul cel mai semnificativ al indicelui.
Rezultatul da trei distributii: a qubitilor circuitului (ancilele sumate), a bitilor masurati
(qubitii sumati) si combinatiile qubiti + ancile cu probabilitate nenula.
"""
from typing import List

from circuit.quantum_circuit import QuantumCircuit
from circuit.gate import Gate, MeasureGate
from .simulation_result import SimulationResult
from .matrix import Matrix

# sub aceasta probabilitate, o combinatie qubiti + ancile este considerata imposibila
ZERO_PROBABILITY = 1e-12


class Simulator:
    def simulate(self, circuit: QuantumCircuit) -> SimulationResult:
        n = circuit.qubitCount()
        gates = sorted(circuit.gates(), key=lambda g: (g.column(), g.qubits()))
        m = sum(isinstance(g, MeasureGate) for g in gates)

        # starea initiala: produsul tensorial al starilor qubitilor, apoi ancilele in |0>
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

        # ancilele sunt ultimii m biti ai indicelui: indicele = (qubitii << m) | ancilele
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
        """Masurarea qubitului portii in ancila data: CNOT de la qubit (control) la ancila (tinta)."""
        return self._apply(state, gate.matrix(), [gate.qubits()[0], ancilla])

    def _apply(self, state: Matrix, matrix: Matrix, qubits: List[int]) -> Matrix:
        """Aplica matricea pe qubitii dati, direct pe vectorul de stare (fara matricea 2^n x 2^n).

        Matricea are baza |qubits[0], qubits[1], ...>, cu primul qubit ca bit cel mai semnificativ
        (CNOT: |control, tinta>; Toffoli: |control1, control2, tinta>). Qubitii pot fi oricare, in orice ordine.
        """
        amplitudes = state.toList()
        dim = len(amplitudes)
        n = dim.bit_length() - 1
        k = len(qubits)
        shifts = [n - 1 - q for q in qubits]  # pozitia bitului fiecarui qubit in indicele starii
        mask = sum(1 << s for s in shifts)
        # offsets[local] = bitii din indicele starii pentru indicele local (in baza matricei)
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
            base = index & ~mask  # qubitii pe care matricea nu actioneaza raman neschimbati
            for out, offset in enumerate(offsets):
                coefficient = u[out][local]
                if coefficient:
                    result[base | offset] += coefficient * a
        return Matrix.fromColumn(result)
