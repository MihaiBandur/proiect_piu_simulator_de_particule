import logging
import os
import sys
from datetime import datetime

from PySide6.QtCore import QElapsedTimer, QObject, Slot

LOGGER_NAME = "utilizare"


def formatSeconds(milliseconds):
    return f"{milliseconds / 1000:.1f} s".replace(".", ",")


def formatDuration(milliseconds):
    if milliseconds < 60_000:
        return formatSeconds(milliseconds)
    minutes, seconds = divmod(round(milliseconds / 1000), 60)
    return f"{minutes} min {seconds} s"


class UsageLog(QObject):
    def __init__(self, folder, parent=None):
        super().__init__(parent)
        self._session = QElapsedTimer()
        self._session.start()
        self._build = QElapsedTimer()
        self._runs = 0
        self._errors = 0
        self._undos = 0
        self._totals = {"errors": 0, "fileErrors": 0, "undos": 0, "redos": 0}

        self._logger = logging.getLogger(LOGGER_NAME)
        self._logger.setLevel(logging.INFO)
        self._logger.propagate = False
        self._handler = None
        self._path = ""
        try:
            os.makedirs(folder, exist_ok=True)
            path = os.path.join(folder, datetime.now().strftime("sesiune_%Y-%m-%d_%H-%M-%S.log"))
            self._handler = logging.FileHandler(path, encoding="utf-8")
        except OSError as error:
            # merge si fara log
            print(f"Logarea utilizarii este dezactivată: {error}", file=sys.stderr)
        else:
            self._path = path
            self._handler.setFormatter(logging.Formatter("%(asctime)s  %(message)s", "%Y-%m-%d %H:%M:%S"))
            self._logger.addHandler(self._handler)
        self._write("Sesiune pornită")

    def path(self):
        return self._path

    @Slot()
    def circuitChanged(self):
        self._startBuild()

    @Slot(str)
    def placementError(self, message):
        self._startBuild()
        self._errors += 1
        self._totals["errors"] += 1
        self._write(f"Eroare: {message}")

    @Slot(str)
    def fileError(self, message):
        self._totals["fileErrors"] += 1
        self._write(f"Eroare de fișier: {message}")

    @Slot(str)
    def undone(self, text):
        self._undos += 1
        self._totals["undos"] += 1
        self._write(f"Anulare: {text}")

    @Slot(str)
    def redone(self, text):
        self._totals["redos"] += 1
        self._write(f"Refacere: {text}")

    @Slot(int, int)
    def runFinished(self, qubitCount, gateCount):
        self._runs += 1
        if self._build.isValid():
            buildTime = f"timp de construire {formatSeconds(self._build.elapsed())}"
        else:
            buildTime = f"timp de construire {formatSeconds(0)} (circuit nemodificat)"
        self._write(f"Simularea {self._runs}: {buildTime}; qubiți: {qubitCount}; porți: {gateCount}; "
                    f"erori: {self._errors}; anulări: {self._undos}")
        self._build.invalidate()
        self._errors = self._undos = 0

    @Slot(str)
    def note(self, text):
        self._write(text)

    @Slot()
    def finish(self):
        if self._handler is None:
            return
        totals = self._totals
        self._write(
            f"Sesiune încheiată după {formatDuration(self._session.elapsed())}: simulări: {self._runs}; "
            f"erori: {totals['errors']}; erori de fișier: {totals['fileErrors']}; "
            f"anulări: {totals['undos']}; refaceri: {totals['redos']}"
        )
        self._logger.removeHandler(self._handler)
        self._handler.close()
        self._handler = None

    def _startBuild(self):
        if not self._build.isValid():
            self._build.start()

    def _write(self, message):
        # un rand per eveniment
        self._logger.info(" ".join(message.split("\n")))
