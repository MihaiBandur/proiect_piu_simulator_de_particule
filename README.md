# Simulator de circuite cuantice

Proiect pentru disciplina Proiectarea Interfețelor Utilizator (PIU).

**Echipa:** Bandur Mihai, Lupu Cosette, Mardare Matei

## Despre proiect

Aplicația este un program desktop în care poți construi și simula circuite cuantice mici, de până la 5 qubiți.
Ne-am inspirat din IBM Quantum Composer, dar am făcut o variantă mai simplă, pentru studenții care abia învață calcul cuantic.

Utilizatorul pune porți pe firele qubiților, apasă Run și vede probabilitatea fiecărei stări.

![Fereastra aplicației](docs/capturi/raport_final/01_fereastra.png)

## Ce poți face în aplicație

- să alegi numărul de qubiți (1–5) și starea inițială a fiecăruia, |0⟩ sau |1⟩
- să adaugi porțile H, X, Y, Z, CNOT, Toffoli și măsurarea, prin click sau drag and drop
- să muți porțile cu mouse-ul și să le ștergi cu click dreapta
- să anulezi și să refaci modificările (Ctrl+Z, Ctrl+Y)
- să vezi rezultatele ca histogramă sau ca tabel
- să salvezi circuitul într-un fișier și să îl deschizi mai târziu
- să mărești textul sau să alegi paleta de culori pentru daltonism, din meniul View

## Instalare și pornire

Este nevoie de Python 3.10 sau mai nou. Singura bibliotecă folosită este PySide6.

Windows:

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

Linux / macOS:

```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 main.py
```

## Un exemplu rapid

1. Apasă pe poarta H din paletă, apoi pe firul q0, la primul pas.
2. Apasă pe CX, apoi pe firul q0, la pasul al doilea.
3. Apasă Run (sau F5).

Stările 0 și 3 apar cu câte 50%. Acesta este circuitul Bell.

## Cum este organizat codul

Am folosit arhitectura MVC: circuitul și simularea sunt separate de interfață, iar legătura dintre ele se face în `main.py`, prin semnale și sloturi.

| Folder / fișier | Ce conține |
| --- | --- |
| `main.py` | pornirea aplicației și legarea componentelor |
| `circuit/` | qubiții, porțile, circuitul, undo/redo, salvarea |
| `simulation/` | calculul rezultatelor |
| `ui/` | fereastra, paleta de porți, zona de circuit, rezultatele, stilul |
| `docs/` | glosarul, testele interfeței, chestionarul, diagramele și capturile |
| `test_logic.py` | testele pentru circuit și simulare |

Testele se rulează cu `python test_logic.py`.

## Cine ce a făcut

- **Bandur Mihai:** modelul circuitului, simularea, undo/redo, salvarea și panoul de rezultate
- **Lupu Cosette:** fereastra principală, paleta de porți, dialogurile și ghidul de stil
- **Mardare Matei:** zona de circuit, adică desenarea porților și interacțiunea cu mouse-ul
