import os
import sys

from PySide6.QtWidgets import QApplication

from circuit.circuit_model import CircuitModel
from circuit.usage_log import UsageLog
from ui.main_window import MainWindow

# in executabilul PyInstaller, __file__ e intr-un folder temporar, deci logurile stau langa .exe
if getattr(sys, "frozen", False):
    APP_FOLDER = os.path.dirname(sys.executable)
else:
    APP_FOLDER = os.path.dirname(os.path.abspath(__file__))
LOG_FOLDER = os.path.join(APP_FOLDER, "logs")


def connectModel(model, window):
    view = window.circuitView
    results = window.resultsView

    def refreshCircuit():
        view.setCircuit(model.qubitCount(), model.gates(), model.initialStates())

    # cereri catre model
    view.gatePlaceRequested.connect(model.addGate)
    view.gateRemoveRequested.connect(model.removeGate)
    view.gateMoveRequested.connect(model.moveGate)
    view.initialStateToggleRequested.connect(model.toggleInitialState)
    window.qubitCountChanged.connect(model.setQubitCount)
    window.clearRequested.connect(model.clear)
    window.newRequested.connect(model.newCircuit)
    window.saveRequested.connect(model.saveFile)
    window.openRequested.connect(model.openFile)
    window.undoRequested.connect(model.undo)
    window.redoRequested.connect(model.redo)
    window.runRequested.connect(model.run)

    # notificari de la model
    for signal in (model.gateAdded, model.gateRemoved, model.gateMoved,
                   model.initialStateChanged, model.circuitReset):
        signal.connect(refreshCircuit)
        signal.connect(results.clearResults)
    model.qubitCountChanged.connect(window.setQubitCount)
    model.modifiedChanged.connect(window.setModified)
    # poarta respinsa
    model.validationError.connect(view.showRejectedGate)
    model.validationError.connect(lambda _gate, message: window.showPlacementError(message))
    model.resultsReady.connect(results.setResults)
    model.fileSaved.connect(window.fileSaved)
    model.fileOpened.connect(window.fileOpened)
    model.fileError.connect(window.showFileError)

    # undo / redo
    undoStack = model.undoStack()
    undoStack.canUndoChanged.connect(window.undoAction.setEnabled)
    undoStack.canRedoChanged.connect(window.redoAction.setEnabled)
    window.undoAction.setEnabled(undoStack.canUndo())
    window.redoAction.setEnabled(undoStack.canRedo())

    refreshCircuit()


def connectUsageLog(log, model, window):
    for signal in (model.gateAdded, model.gateRemoved, model.gateMoved,
                   model.initialStateChanged, model.circuitReset):
        signal.connect(log.circuitChanged)
    # erori de plasare
    window.circuitView.placementError.connect(log.placementError)
    model.validationError.connect(lambda _gate, message: log.placementError(message))
    model.fileError.connect(log.fileError)
    model.undone.connect(log.undone)
    model.redone.connect(log.redone)
    model.resultsReady.connect(lambda *_results: log.runFinished(model.qubitCount(), len(model.gates())))
    window.newRequested.connect(lambda count, _states: log.note(f"Circuit nou cu {count} qubiți"))
    model.fileOpened.connect(lambda path: log.note(f"Fișier deschis: {os.path.basename(path)}"))
    model.fileSaved.connect(lambda path: log.note(f"Fișier salvat: {os.path.basename(path)}"))


if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = MainWindow()
    model = CircuitModel(app)
    connectModel(model, window)
    usageLog = UsageLog(LOG_FOLDER, app)
    connectUsageLog(usageLog, model, window)
    app.aboutToQuit.connect(usageLog.finish)
    window.resize(window.sizeHint())
    window.showMaximized()

    sys.exit(app.exec())
