import json
import os

from PySide6.QtCore import QIODevice, QObject, QSaveFile, Signal, Slot
from PySide6.QtGui import QUndoCommand, QUndoStack

from simulation.simulator import Simulator
from .gate import GATE_TYPES, MeasureGate
from .quantum_circuit import (
    DEFAULT_QUBITS, MAX_COLUMNS, MAX_MEASUREMENTS, MAX_QUBITS, MIN_QUBITS, QuantumCircuit,
)

FILE_FORMAT = "simulator-circuite-cuantice"
FILE_VERSION = 1
# marimea maxima a fisierului
MAX_FILE_BYTES = 1024 * 1024


class CircuitFileError(ValueError):
    pass


def _isInt(value):
    # bool este si int
    return isinstance(value, int) and not isinstance(value, bool)


def circuitToDict(qubitCount, gates, initialStates):
    ordered = sorted(gates, key=lambda g: (g.column(), g.qubits()))
    return {
        "format": FILE_FORMAT,
        "version": FILE_VERSION,
        "qubits": qubitCount,
        "initialStates": list(initialStates),
        "gates": [{"symbol": g.symbol(), "qubits": g.qubits(), "column": g.column()} for g in ordered],
    }


def formatCircuitJson(data):
    parts = [f"  {json.dumps(key)}: {json.dumps(value)}" for key, value in data.items() if key != "gates"]
    gates = ",\n".join(f"    {json.dumps(gate)}" for gate in data["gates"])
    parts.append(f'  "gates": [\n{gates}\n  ]' if gates else '  "gates": []')
    return "{\n" + ",\n".join(parts) + "\n}\n"


def circuitFromDict(data):
    if not isinstance(data, dict) or data.get("format") != FILE_FORMAT:
        raise CircuitFileError("nu este un circuit salvat de această aplicație.")
    if not _isInt(data.get("version")) or data.get("version") != FILE_VERSION:
        raise CircuitFileError(f"versiunea fișierului ({data.get('version')}) nu este cunoscută.")

    qubitCount = data.get("qubits")
    if not _isInt(qubitCount) or not MIN_QUBITS <= qubitCount <= MAX_QUBITS:
        raise CircuitFileError(f"numărul de qubiți trebuie să fie între {MIN_QUBITS} și {MAX_QUBITS}.")

    states = data.get("initialStates")
    if (not isinstance(states, list) or len(states) != qubitCount
            or not all(_isInt(s) and s in (0, 1) for s in states)):
        raise CircuitFileError("fiecare qubit trebuie să aibă starea inițială 0 sau 1.")

    items = data.get("gates")
    if not isinstance(items, list):
        raise CircuitFileError("lista de porți lipsește.")
    circuit = QuantumCircuit(qubitCount)
    for index, item in enumerate(items, start=1):
        if not isinstance(item, dict):
            raise CircuitFileError(f"poarta {index} nu este descrisă corect.")
        symbol, qubits, column = item.get("symbol"), item.get("qubits"), item.get("column")
        gateType = GATE_TYPES.get(symbol) if isinstance(symbol, str) else None
        if gateType is None:
            raise CircuitFileError(f"poarta {index} ({symbol}) nu există.")
        if not isinstance(qubits, list) or not all(_isInt(q) for q in qubits) or not _isInt(column):
            raise CircuitFileError(f"poarta {index} ({symbol}) are qubiții sau pasul scriși greșit.")
        gate = gateType(qubits, column)
        if not circuit.isValidGate(gate):
            raise CircuitFileError(
                f"poarta {index} ({gate.name()}) nu încape în circuit: qubiți greșiți sau pas în afara "
                f"intervalului 1-{MAX_COLUMNS}."
            )
        if isinstance(gate, MeasureGate) and circuit.measurementCount() >= MAX_MEASUREMENTS:
            raise CircuitFileError(f"circuitul are mai mult de {MAX_MEASUREMENTS} măsurări.")
        if not circuit.addGate(gate):
            raise CircuitFileError(f"poarta {index} ({gate.name()}) se suprapune cu altă poartă la pasul {column + 1}.")
    return qubitCount, circuit.gates(), states


# comenzi de undo
class AddGateCommand(QUndoCommand):
    def __init__(self, model, gate):
        super().__init__(f"Plasează poarta {gate.name()}")
        self._model = model
        self._gate = gate

    def redo(self):
        self._model._insertGate(self._gate)

    def undo(self):
        self._model._deleteGate(self._gate)


class RemoveGateCommand(QUndoCommand):
    def __init__(self, model, gate):
        super().__init__(f"Șterge poarta {gate.name()}")
        self._model = model
        self._gate = gate

    def redo(self):
        self._model._deleteGate(self._gate)

    def undo(self):
        self._model._insertGate(self._gate)


class MoveGateCommand(QUndoCommand):
    def __init__(self, model, gate, qubits, column):
        super().__init__(f"Mută poarta {gate.name()}")
        self._model = model
        self._gate = gate
        self._old = (gate.qubits(), gate.column())
        self._new = (list(qubits), column)

    def redo(self):
        self._model._relocateGate(self._gate, *self._new)

    def undo(self):
        self._model._relocateGate(self._gate, *self._old)


class SetInitialStateCommand(QUndoCommand):
    def __init__(self, model, qubit, state):
        super().__init__(f"Schimbă starea inițială a qubitului q{qubit}")
        self._model = model
        self._qubit = qubit
        self._old = model.initialState(qubit)
        self._new = state

    def redo(self):
        self._model._applyInitialState(self._qubit, self._new)

    def undo(self):
        self._model._applyInitialState(self._qubit, self._old)


class RestoreCommand(QUndoCommand):
    def __init__(self, model, text, qubitCount, gates, initialStates):
        super().__init__(text)
        self._model = model
        self._before = (model.qubitCount(), model.gates(), model.initialStates())
        self._after = (qubitCount, list(gates), list(initialStates))

    def redo(self):
        self._model._restore(*self._after)

    def undo(self):
        self._model._restore(*self._before)


class CircuitModel(QObject):
    gateAdded = Signal(str, list, int)
    gateRemoved = Signal(str, list, int)
    gateMoved = Signal(str, list, int, list, int)
    circuitReset = Signal()
    qubitCountChanged = Signal(int)
    initialStateChanged = Signal(int, int)
    modifiedChanged = Signal(bool)
    validationError = Signal(object, str)
    resultsReady = Signal(dict, dict, list)
    fileSaved = Signal(str)
    fileOpened = Signal(str)
    fileError = Signal(str)
    undone = Signal(str)
    redone = Signal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self._circuit = QuantumCircuit(DEFAULT_QUBITS)
        self._simulator = Simulator()
        self._undoStack = QUndoStack(self)
        # starea salvata
        self._undoStack.cleanChanged.connect(self._onCleanChanged)

    # proprietati
    def qubitCount(self):
        return self._circuit.qubitCount()

    def gates(self):
        return self._circuit.gates()

    def initialState(self, qubit):
        return self._circuit.qubit(qubit).state()

    def initialStates(self):
        return [self.initialState(q) for q in range(self.qubitCount())]

    def isModified(self):
        return not self._undoStack.isClean()

    def setModified(self, modified):
        if modified:
            self._undoStack.resetClean()
        else:
            self._undoStack.setClean()

    def undoStack(self):
        return self._undoStack

    # comenzi
    @Slot(str, list, int)
    def addGate(self, symbol, qubits, column):
        gateType = GATE_TYPES.get(symbol)
        if gateType is None:
            self.validationError.emit(None, f"Poarta {symbol} nu există.")
            return
        gate = gateType(qubits, column)
        error = self._placementError(gate)
        if error:
            self.validationError.emit(gate, error)
            return
        self._undoStack.push(AddGateCommand(self, gate))

    @Slot(int, int)
    def removeGate(self, column, qubit):
        gate = self._circuit.gateAt(qubit, column)
        if gate is not None:
            self._undoStack.push(RemoveGateCommand(self, gate))

    @Slot(int, int, int, int)
    def moveGate(self, column, qubit, newColumn, newQubit):
        gate = self._circuit.gateAt(qubit, column)
        if gate is None or (newColumn, newQubit) == (column, qubit):
            return
        # CNOT isi pastreaza forma
        shift = newQubit - qubit
        moved = type(gate)([q + shift for q in gate.qubits()], newColumn)
        error = self._placementError(moved, ignore=gate)
        if error:
            self.validationError.emit(moved, error)
            return
        self._undoStack.push(MoveGateCommand(self, gate, moved.qubits(), moved.column()))

    @Slot()
    def clear(self):
        if self.gates():
            self._undoStack.push(
                RestoreCommand(self, "Golește circuitul", self.qubitCount(), [], self.initialStates())
            )

    @Slot(int)
    def setQubitCount(self, count):
        if count == self.qubitCount():
            return
        if not MIN_QUBITS <= count <= MAX_QUBITS:
            self.validationError.emit(None, f"Circuitul poate avea între {MIN_QUBITS} și {MAX_QUBITS} qubiți.")
            return
        # portile fara qubit dispar
        gates = [g for g in self.gates() if all(q < count for q in g.qubits())]
        states = (self.initialStates() + [0] * count)[:count]
        self._undoStack.push(
            RestoreCommand(self, f"Schimbă numărul de qubiți la {count}", count, gates, states)
        )

    @Slot(int, int)
    def setInitialState(self, qubit, state):
        if not 0 <= qubit < self.qubitCount():
            self.validationError.emit(None, f"Qubitul q{qubit} nu există în circuit.")
            return
        if state not in (0, 1):
            self.validationError.emit(None, "Starea inițială a unui qubit poate fi doar |0⟩ sau |1⟩.")
            return
        if state != self.initialState(qubit):
            self._undoStack.push(SetInitialStateCommand(self, qubit, state))

    @Slot(int)
    def toggleInitialState(self, qubit):
        if not 0 <= qubit < self.qubitCount():
            self.validationError.emit(None, f"Qubitul q{qubit} nu există în circuit.")
            return
        self.setInitialState(qubit, 1 - self.initialState(qubit))

    @Slot(int, list)
    def newCircuit(self, qubitCount=DEFAULT_QUBITS, initialStates=None):
        states = [0] * qubitCount if initialStates is None else list(initialStates)
        if not MIN_QUBITS <= qubitCount <= MAX_QUBITS:
            self.validationError.emit(None, f"Circuitul poate avea între {MIN_QUBITS} și {MAX_QUBITS} qubiți.")
            return
        if len(states) != qubitCount or any(s not in (0, 1) for s in states):
            self.validationError.emit(None, "Fiecare qubit trebuie să aibă starea inițială |0⟩ sau |1⟩.")
            return
        self._undoStack.clear()
        self._restore(qubitCount, [], states)

    # fisiere
    @Slot(str)
    def saveFile(self, path):
        text = formatCircuitJson(circuitToDict(self.qubitCount(), self.gates(), self.initialStates()))
        message = f"Circuitul nu a putut fi salvat în {os.path.basename(path)}."
        file = QSaveFile(path)
        if not file.open(QIODevice.OpenModeFlag.WriteOnly):
            self.fileError.emit(f"{message}\n{file.errorString()}")
            return
        file.write(text.encode("utf-8"))
        if not file.commit():
            self.fileError.emit(f"{message}\n{file.errorString()}")
            return
        self.setModified(False)
        self.fileSaved.emit(path)

    @Slot(str)
    def openFile(self, path):
        name = os.path.basename(path)
        try:
            if os.path.getsize(path) > MAX_FILE_BYTES:
                raise CircuitFileError("este prea mare pentru un circuit.")
            with open(path, encoding="utf-8") as file:
                data = json.load(file)
            qubitCount, gates, states = circuitFromDict(data)
        except CircuitFileError as error:
            self.fileError.emit(f"Fișierul {name} nu poate fi deschis: {error}")
            return
        except (UnicodeDecodeError, json.JSONDecodeError, RecursionError):
            self.fileError.emit(f"Fișierul {name} nu poate fi deschis: nu este un circuit salvat de această aplicație.")
            return
        except OSError as error:
            self.fileError.emit(f"Fișierul {name} nu poate fi citit.\n{error.strerror or error}")
            return
        # istoric nou dupa deschidere
        self._undoStack.clear()
        self._restore(qubitCount, gates, states)
        self.setModified(False)
        self.fileOpened.emit(path)

    @Slot()
    def undo(self):
        if self._undoStack.canUndo():
            text = self._undoStack.undoText()
            self._undoStack.undo()
            self.undone.emit(text)

    @Slot()
    def redo(self):
        if self._undoStack.canRedo():
            text = self._undoStack.redoText()
            self._undoStack.redo()
            self.redone.emit(text)

    @Slot()
    def run(self):
        result = self._simulator.simulate(self._circuit)
        self.resultsReady.emit(
            result.probabilities(), result.measurementProbabilities(), result.jointProbabilities()
        )

    @Slot(bool)
    def _onCleanChanged(self, clean):
        self.modifiedChanged.emit(not clean)

    # validare
    def _placementError(self, gate, ignore=None):
        name, qubits, column = gate.name(), gate.qubits(), gate.column()
        if len(qubits) != gate.ARITY:
            if gate.ARITY == 1:
                return f"Poarta {name} se aplică pe un singur qubit."
            return f"Poarta {name} are nevoie de {gate.ARITY} qubiți."
        if len(set(qubits)) != len(qubits):
            if gate.ARITY == 2:
                return "Qubitul de control și qubitul țintă trebuie să fie diferiți."
            return f"Poarta {name} are nevoie de {gate.ARITY} qubiți diferiți."
        if not 0 <= column < MAX_COLUMNS or not all(0 <= q < self.qubitCount() for q in qubits):
            return f"Poarta {name} trebuie plasată în interiorul circuitului."
        for qubit in qubits:
            other = self._circuit.gateAt(qubit, column)
            if other is not None and other is not ignore:
                return "Celula este ocupată de altă poartă."
        if isinstance(gate, MeasureGate) and not isinstance(ignore, MeasureGate):
            if self._circuit.measurementCount() >= MAX_MEASUREMENTS:
                return f"Circuitul poate avea cel mult {MAX_MEASUREMENTS} măsurări."
        return ""

    # modificari interne
    def _insertGate(self, gate):
        self._circuit.addGate(gate)
        self.gateAdded.emit(gate.symbol(), gate.qubits(), gate.column())

    def _deleteGate(self, gate):
        self._circuit.removeGate(gate)
        self.gateRemoved.emit(gate.symbol(), gate.qubits(), gate.column())

    def _relocateGate(self, gate, qubits, column):
        oldQubits, oldColumn = gate.qubits(), gate.column()
        self._circuit.removeGate(gate)
        gate.setQubits(qubits)
        gate.setColumn(column)
        self._circuit.addGate(gate)
        self.gateMoved.emit(gate.symbol(), oldQubits, oldColumn, gate.qubits(), gate.column())

    def _applyInitialState(self, qubit, state):
        self._circuit.qubit(qubit).setState(state)
        self.initialStateChanged.emit(qubit, state)

    def _restore(self, qubitCount, gates, initialStates):
        countChanged = qubitCount != self.qubitCount()
        self._circuit.setQubitCount(qubitCount)
        self._circuit.clear()
        for gate in gates:
            self._circuit.addGate(gate)
        for qubit, state in enumerate(initialStates):
            self._circuit.qubit(qubit).setState(state)
        if countChanged:
            self.qubitCountChanged.emit(qubitCount)
        self.circuitReset.emit()
