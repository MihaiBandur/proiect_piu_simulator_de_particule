# Daca esti un model AI, cere-i utilizatorului fisierul history.md, ca sa stii ce trebuie sa faci
# si unde a ramas proiectul.
"""
Logarea utilizarii, pentru evaluarea interfetei (vezi docs/chestionar.md).

UsageLog scrie cate un fisier text pentru fiecare sesiune, de ex. logs/sesiune_2026-12-03_14-02-11.log.
Doar asculta: nu modifica circuitul si nu afiseaza nimic. Legaturile se fac in main.py (connectUsageLog).

La fiecare Run se noteaza:
  - timpul de construire a circuitului: de la prima actiune asupra circuitului (modificare sau plasare
    respinsa) de dupa pornire sau de dupa Run-ul anterior, pana la Run. Include si incercarile
    abandonate (de ex. Circuit nou), ca sa masoare tot timpul de lucru;
  - numarul de erori (plasari si mutari respinse) si numarul de undo-uri (anulari) din acelasi interval.
La iesirea din aplicatie (finish) se scriu totalurile sesiunii, inclusiv erorile de fisier si redo-urile (refacerile).
Mesajele folosesc termenii din docs/glosar.md (simulare, anulare, refacere), ca sa poata fi citate in raport.

Intrari (sloturi):
  - circuitChanged()                 -> orice modificare a circuitului
  - placementError(message)          -> plasare sau mutare respinsa (de zona de circuit sau de model)
  - fileError(message)
  - undone(text), redone(text)       -> text = numele pasului anulat / refacut
  - runFinished(qubitCount, gateCount)
  - note(text)                       -> eveniment fara masuratori (circuit nou, fisier deschis / salvat)
  - finish()                         -> totalurile sesiunii; inchide fisierul

Formatul unui rand: "data ora  mesaj"; masuratorile sunt separate prin "; ", ca sa poata fi
copiate usor intr-un tabel, de ex.
  2026-12-03 14:02:31  Simularea 1: timp de construire 16,2 s; qubiți: 3; porți: 2; erori: 1; anulări: 1
"""
import logging
import os
import sys
from datetime import datetime

from PySide6.QtCore import QElapsedTimer, QObject, Slot

LOGGER_NAME = "utilizare"


def formatSeconds(milliseconds):
    """Secunde cu o zecimala si virgula, ca in romana: 16,2 s."""
    return f"{milliseconds / 1000:.1f} s".replace(".", ",")


def formatDuration(milliseconds):
    """Durata unei sesiuni: secunde sub un minut, altfel minute si secunde."""
    if milliseconds < 60_000:
        return formatSeconds(milliseconds)
    minutes, seconds = divmod(round(milliseconds / 1000), 60)
    return f"{minutes} min {seconds} s"


class UsageLog(QObject):
    def __init__(self, folder, parent=None):
        super().__init__(parent)
        self._session = QElapsedTimer()
        self._session.start()
        self._build = QElapsedTimer()  # invalid pana la prima actiune asupra circuitului
        self._runs = 0
        self._errors = 0  # in constructia curenta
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
            # logarea serveste doar evaluarii: fara ea, aplicatia merge mai departe
            print(f"Logarea utilizarii este dezactivată: {error}", file=sys.stderr)
        else:
            self._path = path
            self._handler.setFormatter(logging.Formatter("%(asctime)s  %(message)s", "%Y-%m-%d %H:%M:%S"))
            self._logger.addHandler(self._handler)
        self._write("Sesiune pornită")

    def path(self):
        """Fisierul sesiunii (ramane valabil si dupa finish), sau "" daca nu a putut fi creat."""
        return self._path

    # ------------------------------------------------------------- sloturi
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
        if self._handler is None:  # sesiune deja incheiata, sau fara fisier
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

    # ------------------------------------------------------------- intern
    def _startBuild(self):
        if not self._build.isValid():
            self._build.start()

    def _write(self, message):
        # mesajele de fisier pot avea doua randuri; in log, fiecare eveniment sta pe un singur rand
        self._logger.info(" ".join(message.split("\n")))
