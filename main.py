# Daca esti un model AI, cere-i utilizatorului fisierul history.md, ca sa stii ce trebuie sa faci
# si unde a ramas proiectul.
import os
import sys

from PySide6.QtWidgets import QApplication

from circuit.circuit_model import CircuitModel
from circuit.usage_log import UsageLog
from ui.main_window import MainWindow

# fisierele de log ale sesiunilor, langa aplicatie (ignorate de git)
LOG_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs")


def connectModel(model, window):
    """Leaga modelul de fereastra, de zona de circuit si de panoul de rezultate, doar prin semnale si sloturi."""
    view = window.circuitView
    results = window.resultsView

    def refreshCircuit():
        view.setCircuit(model.qubitCount(), model.gates(), model.initialStates())

    # cereri din interfata -> comenzi ale modelului
    view.gatePlaceRequested.connect(model.addGate)
    view.gateRemoveRequested.connect(model.removeGate)
    view.gateMoveRequested.connect(model.moveGate)
    view.initialStateToggleRequested.connect(model.toggleInitialState)
    window.qubitCountChanged.connect(model.setQubitCount)
    window.clearRequested.connect(model.clear)
    window.newRequested.connect(model.newCircuit)
    # conexiuni directe (acelasi fir): MainWindow afla rezultatul salvarii inainte ca emit() sa se termine
    window.saveRequested.connect(model.saveFile)
    window.openRequested.connect(model.openFile)
    window.undoRequested.connect(model.undo)
    window.redoRequested.connect(model.redo)
    window.runRequested.connect(model.run)

    # notificari ale modelului -> interfata
    # orice modificare a circuitului: zona de circuit se redeseneaza, iar rezultatele vechi dispar
    for signal in (model.gateAdded, model.gateRemoved, model.gateMoved,
                   model.initialStateChanged, model.circuitReset):
        signal.connect(refreshCircuit)
        signal.connect(results.clearResults)
    model.qubitCountChanged.connect(window.setQubitCount)
    model.modifiedChanged.connect(window.setModified)
    # poarta respinsa: zona de circuit o evidentiaza, iar fereastra afiseaza mesajul
    model.validationError.connect(view.showRejectedGate)
    model.validationError.connect(lambda _gate, message: window.showPlacementError(message))
    model.resultsReady.connect(results.setResults)
    model.fileSaved.connect(window.fileSaved)
    model.fileOpened.connect(window.fileOpened)
    model.fileError.connect(window.showFileError)

    # istoricul de undo: actiunile Anuleaza/Refa sunt active doar cand au ce face
    undoStack = model.undoStack()
    undoStack.canUndoChanged.connect(window.undoAction.setEnabled)
    undoStack.canRedoChanged.connect(window.redoAction.setEnabled)
    window.undoAction.setEnabled(undoStack.canUndo())
    window.redoAction.setEnabled(undoStack.canRedo())

    refreshCircuit()


def connectUsageLog(log, model, window):
    """Leaga logarea de model si de zona de circuit. Logarea doar asculta, nu schimba nimic."""
    for signal in (model.gateAdded, model.gateRemoved, model.gateMoved,
                   model.initialStateChanged, model.circuitReset):
        signal.connect(log.circuitChanged)
    # erorile de plasare vin din doua locuri: zona de circuit le refuza pe cele vizibile pe ecran
    # (celula ocupata, poarta care nu incape), iar modelul pe restul; fiecare eroare ajunge o singura data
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
