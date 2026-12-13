# Istoricul proiectului

Evoluția proiectului, pas cu pas: ce s-a făcut, de cine, în ce commit și când a ajuns pe GitHub.
Fișierul este scris pentru membrii echipei și pentru agenții AI care continuă lucrul.

Surse: `git log` (toate commit-urile din `main`) și reflog-ul copiei locale a lui Mihai (push-uri și pull-uri).
Commit-urile cu mesaje vagi („modificare”, „ceva”) sunt descrise după conținutul lor real.

---

## Pe scurt (la 12.12.2026)

- **Tema:** simulator de circuite cuantice (până la 5 qubiți), cu interfață grafică în **Python + PySide6**.
  Repository-ul se numește încă `proiect_piu_simulator_de_particule`, de la tema inițială (vezi commit-ul `3bbcaf4`).
- **Repository:** `github.com/MihaiBandur/proiect_piu_simulator_de_particule`, un singur branch: `main`.
- **Ultimul commit de pe GitHub:** `6e33e27` (12.12.2026, Cosette), comentariile scurtate și README-ul, în [Etapa 19](#etapa-19--pregătirea-pentru-raportul-final-12-decembrie-2026-cosette).
  Peste el: merge-ul cu commit-urile locale `104d710` și `bfff6f2` (măsurarea cu ancile și biții măsurați în Statistics, [Etapele 16–18](#etapa-16--măsurarea-cu-qubit-ancilă-10-decembrie-2026-commit-104d710)), **netrimis încă pe GitHub**.
- **Ce funcționează:** plasarea porților (H, X, Y, Z, CNOT, Toffoli, măsurare) prin clic și drag & drop, mutarea lor cu mouse-ul, ștergerea, undo/redo,
  numărul de qubiți, starea inițială |0⟩/|1⟩, Run cu histograma și tabelul de rezultate, iconițele SVG din toolbar și meniuri,
  salvarea și deschiderea circuitelor (JSON, cu verificarea fișierelor corupte), dialogul „Circuit nou”,
  simbolul de măsurare și linia clasică, tooltip-urile din circuit și evidențierea porții respinse ([Etapa 10](#etapa-10--task-urile-rămase-ale-lui-matei-19-noiembrie-2026-matei-commit-a1459e7)),
  logarea utilizării pentru evaluare (timpul de construire, erorile, anulările; [Etapa 14](#etapa-14--task-urile-rămase-ale-lui-mihai-3-decembrie-2026-commit-c444421)),
  măsurarea cu câte un qubit ancilă, cel mult 5 măsurări, cu eticheta ancilei (a0, a1, …) sub fiecare măsurare ([Etapele 16 și 17](#etapa-16--măsurarea-cu-qubit-ancilă-10-decembrie-2026-commit-104d710)).
- **Ce lipsește:** evaluarea cu utilizatori (chestionarul e gata, nu a fost încă aplicat), imaginile diagramelor (UML, secvență, ierarhia de widget-uri; sursele sunt gata), raportul final și prezentarea.
- **Fereastra:** pornește maximizată, iar spațiul vertical se împarte 2:1 între circuit și Statistics ([Etapa 12](#etapa-12--task-urile-preluate-de-cosette-de-la-mihai-21-noiembrie-2026-commit-urile-5c39b87-și-8eb495c)).
- **Interfața are diacritice**, cu termenii din glosar, iar cifra din spinbox-ul „Qubiți” se vede și la textul „Foarte mare” ([Etapa 13](#etapa-13--diacriticele-și-spinbox-ul-qubiți-26-noiembrie-2026-cosette-commit-51d72cc)).
- **Clasele vechi** (`Qubit`, `Gate`, `QuantumCircuit`, `Matrix`, `SimulationResult`) urmează convențiile Qt: getteri fără `get`, date private ([Etapa 14](#etapa-14--task-urile-rămase-ale-lui-mihai-3-decembrie-2026-commit-c444421)).

### Echipa

Împărțirea sarcinilor vine din documentul „Organizare PIU.pdf” (nu este în repository), unde membrii apar cu alte nume.

| Persoană | Identitate în git | Nume în PDF | Responsabilități | Unde lucrează |
| --- | --- | --- | --- | --- |
| Bandur Mihai | `MihaiBandur` | Miami | modelul, simularea, rezultatele (histogramă, tabel), undo/redo, salvare, logare | `circuit/`, `simulation/`, `main.py` |
| Mardare Matei | `mateimardare` | Maitreyi | zona de circuit (desenare, mouse, drag & drop) | `ui/circuit_view.py` |
| Lupu Cosette | `Cosette`, `Cosette195` | Cosette | fereastra principală, paleta de porți, dialogurile, ghidul de stil | `ui/`, `docs/` |

Matei a scris și prima versiune a logicii (`circuit/`, `simulation/`) și diagrama UML inițială (Etapa 2).

---

## Cronologie

### Etapa 1 — Pornirea repository-ului (1–8 octombrie 2026)

| Commit | Data | Autor | Mesaj | Ce conține |
| --- | --- | --- | --- | --- |
| `f8b0922` | 01.10 12:28 | MihaiBandur | first commit | `README.md` cu tema inițială, „proiect_piu_simulator_de_particule” |
| `3bbcaf4` | 07.10 15:20 | Cosette195 | Rename project from particle simulator to quantum circuit | tema se schimbă în circuit cuantic (`README.md`) |
| `3051bd8` | 08.10 12:50 | mateimardare | Initial commit | `README.md` într-un istoric separat, creat local de Matei (a doua rădăcină a istoricului) |
| `36e30cd` | 08.10 12:56 | MihaiBandur | version 0.1 | `.gitignore` (Python, Qt, macOS), `history.md` gol, `requirments.txt` (PySide6), `main.py` cu exemplul „Hello World” din PySide6 |
| `ff526d4` | 08.10 12:57 | mateimardare | Merge branch 'main' of github.com:… | unește istoricul lui Matei (`3051bd8`) cu cel de pe GitHub |
| `554486b` | 08.10 13:11 | Cosette | modificare | `.gitignore`: ignoră folderul `piu/` (mediul virtual) |

Observație: istoricul are două commit-uri fără părinte (`f8b0922` și `3051bd8`), unite prin merge-ul `ff526d4`.

### Etapa 2 — Diagrama UML și logica de simulare (10 octombrie 2026, Matei)

| Commit | Data | Autor | Mesaj | Ce conține |
| --- | --- | --- | --- | --- |
| `7a6c2c2` | 10.10 20:47 | mateimardare | diagrama uml pentru proiect -- pentru inceput | `diagram.uml` (PlantUML): pachetele GUI, Circuit, Simulation, Statistics, gândite pentru PyQt6 |
| `e93b54d` | 10.10 20:48 | mateimardare | Merge branch 'main' of github.com:… | aduce commit-ul `554486b` al lui Cosette |
| `0916772` | 10.10 21:56 | mateimardare | o implementare a logicii (urmeaza si gui-ul) dupoa diagrama uml initiala | `quantum_simulator.py`: prototip complet într-un singur fișier, pe **PyQt6** (571 de linii); `simulation/matrix.py`, `simulation/simulator.py`, `simulation/simulation_result.py`; fereastra din `main.py` mărită la 1200 × 800 |
| `0f1ca56` | 10.10 22:09 | mateimardare | si un mic test de verificare a modulelor; urmeaza testarea logicii | `circuit/gate.py` (H, X, Y, Z, CNOT, `GATE_TYPES`), `circuit/quantum_circuit.py`, `circuit/qubit.py`, `dependencies.py` (importuri comune, inclusiv PyQt6), `test_logic.py` (doar importuri); `quantum_simulator.py` adăugat în `.gitignore` |

Consecințe descoperite mai târziu (reparate în Etapa 5):
- `dependencies.py` importa PyQt6, deci modelul nu se putea importa în proiectul bazat pe PySide6.
- `quantum_simulator.py` a fost pus în `.gitignore`, dar era deja urmărit de git, așa că regula nu avea efect.

### Etapa 3 — Interfața: fereastra, paleta, dialogurile, stilul (15 octombrie 2026, Cosette)

| Commit | Data | Autor | Mesaj | Ce conține |
| --- | --- | --- | --- | --- |
| `7f738a6` | 15.10 12:20 | Cosette | Fereastra principala si folderul ui | `ui/main_window.py`: scheletul ferestrei (meniuri, toolbar cu Run / qubiți / Clear, panourile Operations, Q Circuit, Statistics ca placeholder-e); `ui/style.py`; `main.py` pornește `MainWindow`; `.vscode/settings.json` |
| `52fec05` | 15.10 12:31 | Cosette | Paleta de porti | `ui/gate_palette.py`: `GateButton` (derivat din `QAbstractButton`), porțile grupate după rol, drag cu `QDrag` și tipul MIME `application/x-quantum-gate` |
| `6935e19` | 15.10 12:38 | Cosette | Dialoguri si legarea actiunilor | confirmarea la închidere (Save / Discard / Cancel), confirmarea la golire, dialogurile Open/Save, semnalele ferestrei către model |
| `6489b18` | 15.10 12:45 | Cosette | Ghidul de stil | `ui/style.py`: culori, paletă pentru daltonism (Okabe-Ito), scara de spațieri, minim 10 pt, font scalabil (meniul View); `docs/glosar.md` |
| `de3eff3` | 15.10 13:10 | Cosette | Testul de redimensionare si diagrama ierarhiei de widgeturi | `docs/test_redimensionare.md` cu capturi; paleta trece de la `Fixed` la `Preferred` (titlurile erau tăiate la font mare); `docs/capturi/ierarhie_widgeturi.png` și `docs/ierarhie_widgeturi.dot` (din greșeală, `.dot` conținea textul testului) |

### Etapa 4 — Zona de circuit (22 octombrie 2026, Matei)

| Commit | Data | Autor | Mesaj | Ce conține |
| --- | --- | --- | --- | --- |
| `02d37b2` | 22.10 12:08 | mateimardare | ceva | `ui/circuit_view.py` (551 de linii): `CircuitView`, desenat în `paintEvent`, cu grilă, fire, porți, CNOT, hover, previzualizare, drag & drop, tastatură, `sizeHint`; stilurile de desenare în `ui/style.py`; zona de circuit înlocuiește placeholder-ul din `MainWindow` |

Starea după acest commit: interfața arăta circuitul, dar porțile nu se puteau plasa.
Zona de circuit trimitea cererea `gatePlaceRequested`, însă nu exista încă un model care s-o primească.

### Etapa 5 — Reparări și modelul MVC (24 octombrie 2026, commit `0c2e97d`)

Lucru făcut de Mihai împreună cu Claude Code.

| Commit | Data | Autor | Mesaj | Ce conține |
| --- | --- | --- | --- | --- |
| `0c2e97d` | 24.10 17:17 | MihaiBandur | MVC implemented | toate modificările descrise mai jos, plus `history.md` |

**Reparări de bug-uri:**
1. `circuit/gate.py` și `circuit/quantum_circuit.py` importă direct din biblioteca standard. `dependencies.py` (care importa PyQt6) a fost șters.
2. `QuantumCircuit.addGate()` respinge porțile invalide (`isValidGate()`): qubiți inexistenți, CNOT cu controlul egal cu ținta, număr greșit de qubiți, coloană negativă.
   Înainte, unele dintre ele opreau simularea cu eroare (`negative shift count`) sau dădeau probabilități cu suma 0.
3. `setQubitCount()` și constructorul aruncă `ValueError` în afara intervalului 1–5. Limitele sunt constante: `MIN_QUBITS`, `MAX_QUBITS`, `DEFAULT_QUBITS`.
4. Măsurarea („M”, `MeasureGate`) există acum și în `GATE_TYPES`, nu doar în paletă.
   Simulatorul o tratează cu proiectori, separând starea în ramuri, deci e corectă și la mijlocul circuitului.
   `SimulationResult.getState()` întoarce `None` când rezultatul măsurării nu e sigur.
5. `MainWindow`: Save, Save As și Open schimbă fișierul curent și anunță succesul doar după confirmarea modelului (`fileSaved()`, `fileOpened()`).
   Înainte, mesajul „salvat” apărea chiar dacă salvarea eșua, iar aplicația se putea închide pierzând modificările.
6. `MainWindow.setQubitCount()`: slot nou, prin care modelul actualizează spinbox-ul fără să retrimită cererea.
7. `CircuitView`: swipe-ul orizontal pe trackpad derulează circuitul; Delete șterge doar poarta din celula cursorului; valorile fixe din cod au devenit constante (`style.CIRCUIT_CONTROL_LINE_WIDTH`).
8. `requirments.txt` → `requirements.txt`; `quantum_simulator.py` scos din git (rămâne pe disc și e ignorat); `docs/ierarhie_widgeturi.dot` refăcut ca sursă Graphviz.

**Modelul MVC (sarcinile lui Mihai):**
- `circuit/circuit_model.py` (nou): `CircuitModel`, derivat din `QObject`.
  - **Semnale:** `gateAdded`, `gateRemoved`, `gateMoved`, `circuitReset`, `qubitCountChanged`, `initialStateChanged`, `modifiedChanged`, `validationError(poartă, mesaj)`, `resultsReady`.
  - **Comenzi:** `addGate`, `removeGate`, `moveGate`, `clear`, `setQubitCount`, `setInitialState`, `toggleInitialState`, `newCircuit`, `undo`, `redo`, `run`.
  - Toate modificările trec prin `QUndoStack`, fiecare operație fiind un pas de undo.
- `main.py`: funcția `connectModel()` leagă modelul de fereastră și de zona de circuit, doar prin semnale și sloturi.
  Funcția `showResultsPreview()` afișează provizoriu rezultatele în bara de stare, până la histogramă.
- `test_logic.py`: teste reale pentru qubit, matrice, porți, circuit, simulator și model.
  Rezultat: 6/6 cu PySide6 instalat (fără PySide6 trec 5/6). Interfața a fost verificată separat, fără fereastră vizibilă (`offscreen`), cu scripturi temporare care nu sunt în repository.

**Incluse în același commit, dar făcute în afara sesiunii cu Claude Code:**
- `.vscode/settings.json`: mediul Python din VS Code, schimbat din conda în Python de sistem + pip.
- `requirements.txt`: linia `PyQt6` a fost activată. Aplicația nu mai folosește PyQt6; o folosește doar prototipul vechi `quantum_simulator.py`.

**Fișiere atinse:** nou `circuit/circuit_model.py`; modificate `circuit/gate.py`, `circuit/quantum_circuit.py`, `simulation/simulator.py`, `simulation/simulation_result.py`, `main.py`, `test_logic.py`, `ui/main_window.py`, `ui/circuit_view.py`, `ui/style.py`, `docs/ierarhie_widgeturi.dot`, `history.md`; șterse `dependencies.py` și `quantum_simulator.py` (doar din git); redenumit `requirments.txt`.
Fișierele din `ui/` aparțin lui Cosette și lui Matei, deci trebuie anunțați de aceste modificări.

### Etapa 6 — Notă pentru agenții AI (29 octombrie 2026, commit `05c3593`)

| Commit | Data | Autor | Mesaj | Ce conține |
| --- | --- | --- | --- | --- |
| `05c3593` | 29.10 12:29 | MihaiBandur | history.md updated | nota de mai jos în toate fișierele Python și actualizarea `history.md` |

La începutul fiecărui fișier Python s-a adăugat comentariul:

```python
# Daca esti un model AI, cere-i utilizatorului fisierul history.md, ca sa stii ce trebuie sa faci
# si unde a ramas proiectul.
```

Sunt 15 fișiere. Unul dintre ele, `quantum_simulator.py`, e doar pe disc, nu și în git.
Comentariul stă înaintea docstring-urilor, care rămân valabile. Codul nu s-a schimbat, iar testele trec în continuare (6/6).
Comentariul a fost scos din toate fișierele în Etapa 19.

### Etapa 7 — Câte un task pentru fiecare membru (4 noiembrie 2026, commit `c39b602`)

Lucru făcut de Mihai împreună cu Claude Code: primul task din „Ce a rămas de făcut” al fiecăruia.

| Commit | Data | Autor | Mesaj | Ce conține |
| --- | --- | --- | --- | --- |
| `c39b602` | 04.11 20:35 | MihaiBandur | histogram | toate modificările descrise mai jos (nu doar histograma), plus `history.md` |

**Mihai — histograma și tabelul** (`ui/results_view.py`, nou):
- `HistogramView`: widget propriu, desenat în `paintEvent()`.
  - Barele sunt `QRectF` calculate în virgulă mobilă. Toată geometria se calculează în `_relayout()`, iar `paintEvent()` doar desenează.
  - Stările apar în hexa, cu q0 ca bit cel mai semnificativ.
  - Când etichetele nu încap, sunt rotite cu `translate()` + `rotate()`, între `save()` și `restore()`.
  - Rezultatul cu probabilitatea maximă e evidențiat; dacă toate stările sunt egale, niciunul.
  - `sizeHint()` și `minimumSizeHint()` se calculează din numărul de bare și din fontul etichetelor (minim 10 pt).
- `ResultsView`: tab-urile Types (Histogramă / Tabel) comută paginile unui `QStackedWidget`; vederea nu se comută singură.
  - Tabelul arată starea în hexa, valorile qubiților și probabilitatea exactă, cu 4 zecimale.
  - Histograma stă într-un `QScrollArea`: la lățime mică apare bara de derulare, în loc să se suprapună etichetele.
- Panoul Statistics din `MainWindow` folosește acum `ResultsView`. În `main.py`, `resultsReady` merge la panou, iar orice modificare a circuitului șterge rezultatele vechi.
  Afișarea provizorie din bara de stare (`showResultsPreview`) a fost scoasă.
- Culorile și dimensiunile histogramei sunt în `ui/style.py`, secțiunea „Rezultatele (Mihai)”.

**Matei — mutarea porților cu mouse-ul** (`ui/circuit_view.py`):
- Pașii, cum cere PDF-ul:
  - `mousePressEvent` apucă poarta;
  - `mouseMoveEvent` arată umbra pe celula țintă, sau celula în roșu dacă mutarea nu e permisă;
  - `mouseReleaseEvent` aliniază pe grilă și trimite **o singură** cerere, `gateMoveRequested(column, qubit, newColumn, newQubit)`, deci un singur pas de undo.
- Mutarea pornește abia după distanța standard de drag, așa că un clic simplu rămâne selecție. Esc anulează mutarea.
- Poarta mutată rămâne selectată, iar CNOT-ul își păstrează forma.
- Cursorul arată o mână deschisă peste porți și o mână închisă în timpul mutării.
- În `main.py`, `gateMoveRequested` este legat de `CircuitModel.moveGate`.

**Cosette — iconițe SVG** (`ui/svg_icons.py` și `ui/icons/*.svg`, noi):
- Iconițe pentru Run, Golește circuitul, Nou, Deschide, Salvează, Anulează și Refă.
- Se desenează vectorial, la rezoluția ecranului (o iconiță de 24 px are 48 de pixeli reali la 200%), deci nu se pixelizează la scalare.
- Culoarea e cea a textului din paleta sistemului (estompată când acțiunea e dezactivată); iconița Run folosește culoarea textului butonului din ghidul de stil.
- În toolbar, iconița stă lângă text, iar mărimea ei urmează mărimea textului aleasă din meniul View.
- Porțile din paletă și din circuit erau deja desenate vectorial (`QPainter`), deci nu aveau nevoie de fișiere SVG.

**Reparat pe parcurs:** regula `Icon?` din `.gitignore` (pentru fișierele „Icon” ascunse de macOS) prindea și folderul `ui/icons/`, pentru că pe macOS git nu face diferența între litere mari și mici.
S-a adăugat excepția `!ui/icons/`. Fără ea, SVG-urile n-ar fi ajuns pe GitHub, iar aplicația colegilor s-ar fi oprit la pornire.

**Verificare:** `test_logic.py` 6/6. Separat, fără fereastră vizibilă, au trecut toate verificările scrise pentru cele trei task-uri, cu scripturi temporare care nu sunt în repository:
histograma și tabelul (Bell, 32 de stări, rotirea etichetelor, ștergerea la modificare), mutarea (undo, CNOT, celulă ocupată, clic, Esc) și iconițele (scalare 2×, culori, stare dezactivată).

**Fișiere atinse:** noi `ui/results_view.py`, `ui/svg_icons.py`, `ui/icons/*.svg` (7); modificate `main.py`, `ui/main_window.py`, `ui/circuit_view.py`, `ui/style.py`, `.gitignore`, `history.md`.
Matei și Cosette trebuie anunțați: task-urile lor au fost făcute în fișierele lor.

### Etapa 8 — Poarta Toffoli (5 noiembrie 2026, Matei, commit `c1725c3`)

| Commit | Data | Autor | Mesaj | Ce conține |
| --- | --- | --- | --- | --- |
| `c1725c3` | 05.11 11:26 | mateimardare | toffifee | `circuit/gate.py`: clasa `ToffoliGate` („Toffoli”, simbolul `CCX`, 3 qubiți), cu matricea 8 × 8 construită cu `numpy` |

Probleme găsite la integrare (reparate în Etapa 9):
- `gate.py` importa `numpy`, care nu este în `requirements.txt` și nici în `.venv`.
  Aplicația nu mai pornea, iar `test_logic.py` dădea 2/6 (`ModuleNotFoundError: No module named 'numpy'`).
- Poarta nu era în `GATE_TYPES`, în paletă sau în zona de circuit, deci nu putea fi folosită.
- Simulatorul trata doar porți pe 1 sau 2 qubiți (`c, t = gate.qubits`), așa că un Toffoli în circuit ar fi oprit simularea cu eroare.

### Etapa 9 — Al doilea rând de task-uri (5 noiembrie 2026, commit `56cab01`)

Lucru făcut de Mihai împreună cu Claude Code: integrarea porții Toffoli și următorul task din „Ce a rămas de făcut” al fiecăruia.

| Commit | Data | Autor | Mesaj | Ce conține |
| --- | --- | --- | --- | --- |
| `56cab01` | 05.11 13:07 | MihaiBandur | save updated | toate modificările descrise mai jos (nu doar salvarea), plus `history.md` |

**Toffoli — integrarea în toată aplicația:**
- `circuit/gate.py`: `numpy` a fost scos. Matricea este identitatea 8 × 8 (`Matrix.identity`) cu rândurile |110⟩ și |111⟩ schimbate între ele.
  Clasa, numele, simbolul și comentariul lui Matei au rămas. `CCX` a fost adăugat în `GATE_TYPES`.
- `simulation/simulator.py`: `_expand()` lucrează acum cu porți pe oricâți qubiți, în orice ordine (ex. Toffoli cu controalele q4 și q1 și ținta q2).
  Pentru CNOT dă exact aceleași matrice ca vechiul cod, verificat pe toate cele 40 de perechi de qubiți (2–5 qubiți).
- `circuit/circuit_model.py`: mesaj propriu pentru Toffoli cu qubiți repetați („Poarta Toffoli are nevoie de 3 qubiți diferiți”).
- Paleta (Cosette): butonul `CCX` (Toffoli) în grupul „Porți controlate”.
- Zona de circuit (Matei): plasarea și desenul sunt descrise mai jos, la Matei.
- `docs/glosar.md`: Toffoli și `CCX`, plus termenii noi „linie clasică”, „pas” și „circuit nou”.

**Mihai — salvarea și încărcarea** (`circuit/circuit_model.py`, `main.py`):
- Formatul fișierului: JSON, câte o poartă pe rând, descris în docstring-ul modulului:
  ```json
  {
    "format": "simulator-circuite-cuantice",
    "version": 1,
    "qubits": 3,
    "initialStates": [0, 1, 0],
    "gates": [
      {"symbol": "H", "qubits": [0], "column": 0},
      {"symbol": "CCX", "qubits": [0, 1, 2], "column": 1}
    ]
  }
  ```
- `saveFile(path)` scrie prin `QSaveFile`: dacă scrierea eșuează, fișierul vechi rămâne neatins.
  La succes, apelează `setModified(False)` și emite `fileSaved(path)`.
- `openFile(path)` verifică tot fișierul înainte să înlocuiască circuitul curent:
  - mărimea fișierului (maximum 1 MB), JSON-ul (inclusiv cel imbricat prea adânc), formatul și versiunea;
  - numărul de qubiți (1–5) și câte o stare inițială 0/1 pentru fiecare qubit; valorile `true`/`false` nu trec drept 1/0;
  - fiecare poartă: simbol cunoscut, qubiți existenți și diferiți, pas între 1 și 1000, fără suprapuneri.
  - La succes, istoricul de undo se șterge, ca la un circuit nou, și se emite `fileOpened(path)`.
- Orice eroare ajunge prin `fileError(mesaj)` la `MainWindow.showFileError()` (dialog), iar circuitul rămâne neschimbat.
  Mesajul arată doar numele fișierului și ce anume e greșit, ex. „poarta 9 (Hadamard) se suprapune cu alta poartă la pasul 2”.
- `circuit/quantum_circuit.py`: limita nouă `MAX_COLUMNS = 1000` (pași). O verifică și modelul la plasare, ca orice circuit salvat să poată fi redeschis.
- `newCircuit(qubitCount, initialStates)` primește acum valorile din dialogul Cosettei; fără argumente, face ca înainte un circuit cu 3 qubiți în |0⟩.
- `main.py`: `saveRequested` / `openRequested` merg la model, iar `fileSaved`, `fileOpened` și `fileError` merg la fereastră.
  Conexiunile sunt directe, deci `MainWindow._saveTo()` află rezultatul salvării înainte să continue (de ex. la închiderea ferestrei).

**Matei — simbolul de măsurare și linia clasică** (`ui/circuit_view.py`, secțiunea lui din `ui/style.py`):
- Măsurarea se desenează ca aparat de măsură: arc și ac, cu `RoundCap`, cu grosimea proporțională cu poarta.
  Simbolul e desenat în coordonate locale (`save` / `translate` / `rotate` / `restore`).
- Linia clasică: după o măsurare, firul qubitului devine linie dublă până la următoarea poartă de pe același qubit.
  Dacă după măsurare nu mai urmează nicio poartă, linia dublă merge până la capătul circuitului.
  Linia dublă nu continuă după următoarea poartă, pentru că simulatorul permite porți după măsurare (ex. H, M, H), iar după o poartă qubitul nu mai are o valoare sigură.
- Toffoli în circuit:
  - clicul pune primul control pe qubitul ales, iar poarta ocupă trei qubiți alăturați;
  - ținta e jos, sau sus când clicul e pe ultimul qubit, ca la CNOT;
  - desenul are două puncte de control, ⊕ pe țintă și linia dintre ele;
  - cu mai puțin de 3 qubiți apare „Poarta Toffoli are nevoie de cel puțin 3 qubiți”.
- În paletă, măsurarea rămâne „M”: paleta arată numele porților, iar circuitul notația standard (la fel ca la CX).

**Cosette — dialog cu `QFormLayout`** (`ui/new_circuit_dialog.py`, nou; `ui/main_window.py`):
- File > Nou deschide „Circuit nou”: un formular cu numărul de qubiți (`QSpinBox`) și starea inițială a fiecărui qubit (`QComboBox` |0⟩/|1⟩).
  - Rândurile qubiților în plus sunt ascunse cu `setRowVisible()`, iar dialogul își schimbă înălțimea odată cu ele (`SetFixedSize`).
  - Butoanele sunt „Creeaza” și „Renunta” (`QDialogButtonBox`); eticheta „&Numar de qubiti” are scurtătură, iar listele de stări au nume accesibile.
- Întâi apare formularul, iar întrebarea despre modificările nesalvate vine doar dacă utilizatorul confirmă.
  Semnalul `newRequested` trimite acum `(qubitCount, initialStates)`.
- Textele noi sunt fără diacritice, ca restul interfeței, până la task-ul cu diacriticele.

**Verificare:**
- `test_logic.py`: 8/8. Teste noi: „Poarta Toffoli” (tabelul de adevăr, qubiți în altă ordine, control în superpoziție) și „Fisiere”.
  „Fisiere” verifică salvarea și redeschiderea, 20 de fișiere corupte, un fișier inexistent, unul prea mare și o salvare eșuată.
- Separat, fără fereastră vizibilă, cu scripturi temporare care nu sunt în repository:
  - plasarea Toffoli prin clic pe fiecare rând;
  - Nou → dialog → model;
  - Salvează și Deschide prin fereastră (titlu, „modificat”, undo dezactivat);
  - dialogul de eroare la fișier corupt și salvarea eșuată;
  - capturi ale circuitului (normal și cu text mare + paleta pentru daltonism), ale paletei și ale dialogului cu 2 și cu 5 qubiți.

**Observat pe 05.11, nereparat:** panoul Statistics ia mereu 284 px în înălțime, chiar și gol.
La fereastra implicită (1100 × 720), zona de circuit primește 310 px, iar de la 4 qubiți are nevoie de derulare verticală (cere 349 px la 4 qubiți și 418 px la 5).
Problema vine din Etapa 7; o soluție posibilă este un `QSplitter` între circuit și rezultate.
**Reparat în Etapa 12** cu factori de întindere 2:1 între circuit și Statistics.

**Fișiere atinse:** nou `ui/new_circuit_dialog.py`; modificate `circuit/gate.py`, `circuit/quantum_circuit.py`, `circuit/circuit_model.py`, `simulation/simulator.py`, `main.py`, `test_logic.py`, `ui/circuit_view.py`, `ui/gate_palette.py`, `ui/main_window.py`, `ui/style.py`, `docs/glosar.md`, `history.md`.
Matei trebuie anunțat că `numpy` a fost scos din poarta lui și că zona de circuit s-a schimbat. Cosette trebuie anunțată pentru paletă, fereastră, glosar și dialogul nou.

### Etapa 10 — Task-urile rămase ale lui Matei (19 noiembrie 2026, Matei, commit `a1459e7`)

Lucru făcut cu Claude Code, peste commit-ul `53b07ed` al Cosettei. Între Etapa 9 și această etapă au apărut pe GitHub `56cab01` („save updated”, Mihai: Etapa 9) și `53b07ed` („Finisare taskuri Cosette (conform curs)”, descris în Etapa 11).

| Commit | Data | Autor | Mesaj | Ce conține |
| --- | --- | --- | --- | --- |
| `a1459e7` | 19.11 10:15 | mateimardare | mici adaugiri.. | modificările descrise mai jos; a adus în git și prototipul vechi `ui/circuit_ui.py` |
| `3d870c8` | 19.11 10:34 | Cosette | Screenshoturi de functionare si ierarhie_widgeturi actualizata | figurile raportului intermediar și imaginea ierarhiei de widget-uri |
| `8730de8` | 19.11 10:34 | Cosette | Merge branch 'main' of … | unește `3d870c8` cu `a1459e7` |
| `d13bc79` | 19.11 10:36 | Cosette | Sters circuit_ui.py | șterge prototipul vechi `ui/circuit_ui.py` (PyQt6, nefolosit) |

**Matei — zona de circuit** (`ui/circuit_view.py`, secțiunea lui din `ui/style.py`, `main.py`):
- **Porțile în coordonate locale:** fiecare poartă se desenează între `save()` și `restore()`, după un `translate()`.
  - Porțile pe un qubit și măsurarea au originea în centrul porții, iar simbolul de măsurare se mută de acolo la baza arcului.
  - CNOT și Toffoli au originea pe coloana porții, la firul q0. Qubitul q are y local = q × înălțimea rândului, iar ⊕ are încă o translație, în centrul cercului.
  - Captura circuitului e identică pixel cu pixel cu cea dinainte (H, CX, CCX cu qubiții în altă ordine, M, linia clasică).
- **Tooltip pe circuit** (`viewportEvent`, `QEvent.ToolTip`, `QToolTip.showText` cu dreptunghiul porții):
  - pe poartă: numele, simbolul, descrierea din `PALETTE_GATES`, controalele și ținta (sau qubitul) și pasul;
  - pe eticheta qubitului: starea inițială;
  - în timpul mutării nu apare, iar pe celulele goale se ascunde.
- **Poarta respinsă:** slotul nou `showRejectedGate(gate, message)` este legat în `main.py` de `CircuitModel.validationError`.
  - Celulele porții respinse se colorează în roșu și primesc un contur (`style.rejectedPen()`, cu `RoundJoin`) timp de `CIRCUIT_REJECTED_MS` = 1,5 s.
  - Același semn apare și la plasările și mutările refuzate chiar de zona de circuit (celulă ocupată, poartă care nu încape).
  - `gate = None` e ignorat. Qubiții din afara circuitului nu se desenează. Orice modificare a circuitului șterge evidențierea.
- **Stilurile `QPen`:** `DashLine` (cursorul de tastatură), `RoundCap` (măsurarea), `RoundJoin` (poarta respinsă), linia dublă (linia clasică). PDF-ul nu e în repository, deci nu s-a putut verifica dacă se cere altceva.

**Verificare:** `test_logic.py` 8/8. Separat, fără fereastră vizibilă, cu scripturi temporare care nu sunt în repository:
- comparația capturilor înainte/după;
- evidențierea poziției respinse de model, dispariția ei după 1,5 s, `None` ignorat;
- evidențierea la clic pe celulă ocupată și la mutarea cu mouse-ul pe celulă ocupată, cu circuitul neschimbat;
- tooltip-urile pe Toffoli, pe H, pe eticheta unui qubit și pe o celulă goală.

**De observat:** `ui/circuit_ui.py` era un prototip vechi pe PyQt6: importa `dependencies`, șters în Etapa 5, și nu era folosit de aplicație. A fost șters în `d13bc79`.

**Fișiere atinse:** `ui/circuit_view.py`, `ui/style.py`, `main.py`, `history.md`.

### Etapa 11 — Finisarea părții Cosettei (19 noiembrie 2026, Cosette, commit `53b07ed`)

Lucru făcut cu Claude, înainte de Etapa 10 (Etapa 10 pornește de la acest commit). Descris aici ulterior.

| Commit | Data | Autor | Mesaj | Ce conține |
| --- | --- | --- | --- | --- |
| `53b07ed` | 19.11 | Cosette | Finisare taskuri Cosette (conform curs) | curățarea fișierelor Cosettei, afișarea rezultatelor în convenția IBM, documentele din `docs/` actualizate, capturile raportului intermediar |

**Curățarea fișierelor Cosettei**, pe varianta cea mai nouă (inclusiv ce adăugase Mihai):
- scopul: cod scurt, cu puține comentarii, care folosește doar ce se poate justifica din curs sau din raportul inițial;
- comportamentul a rămas același: capturile ferestrei sunt identice pixel cu pixel cu cele de dinainte, iar `test_logic.py` trece;
- `ui/gate_palette.py`: scoase `changeEvent`, getter-ii și metoda `buttons()` nefolosite, `mouseReleaseEvent` (doar apela clasa de bază), cursorul în formă de mână; `sizeHint()` și `minimumSizeHint()` folosesc o singură funcție; tooltip-ul nu mai folosește HTML;
- `ui/style.py` (secțiunea Cosettei): scoase valorile nefolosite (`SPACING_L`, `SPACING_XL`, `GATE_SINGLE_WIDTH_FACTOR`, `isColorblindMode()`) și resturile panourilor provizorii (`placeholderQss()` și culorile lor);
- `ui/main_window.py`: scos codul panourilor provizorii și `_showStatusMessage()` (semnalele merg direct la `statusBar().showMessage`); dialogul Save / Discard / Cancel e în `_maybeSave()`, ca în exemplul din curs (C6);
- `ui/new_circuit_dialog.py`: scoase setările care repetau valorile implicite (`setRowWrapPolicy`, `setFocus`, limitarea manuală a valorii) și tooltip-urile care repetau etichetele;
- `ui/svg_icons.py`: motorul propriu de iconițe (`QIconEngine`, `QSvgRenderer`) este înlocuit cu `QIcon` încărcat direct din fișierul SVG (desenat tot vectorial); `ui/icons/run.svg` are culoarea albă în fișier.

**Afișarea rezultatelor în convenția IBM / Qiskit** (`ui/results_view.py`):
- q0 este acum bitul cel mai puțin semnificativ, ca în IBM Quantum Composer (de ex. X pe q0, cu 3 qubiți, dă starea 1, nu 4);
- se schimbă doar afișarea (`bits[::-1]` în `rankResults`); modelul și semnalul `resultsReady` dau în continuare biții cu q0 primul.

**Documentare** (`docs/`):
- `docs/ierarhie_widgeturi.dot` și imaginea lui: zona de circuit și panoul de rezultate reale în locul panourilor provizorii, plus butonul `CCX`;
- `docs/test_redimensionare.md`: testul refăcut pe aplicația integrată, fără diacritice;
- `docs/glosar.md`: fără diacritice;
- `docs/capturi/raport_intermediar/`: cele 5 figuri ale raportului intermediar.

### Etapa 12 — Task-urile preluate de Cosette de la Mihai (21 noiembrie 2026, commit-urile `5c39b87` și `8eb495c`)

Lucru făcut cu Claude. Cosette a preluat două task-uri din lista lui Mihai, apropiate de partea ei (fereastra, layout-ul, evaluarea interfeței), în schimbul task-urilor ei făcute de Mihai (iconițele SVG, dialogul „Circuit nou”).

| Commit | Data | Autor | Mesaj | Ce conține |
| --- | --- | --- | --- | --- |
| `5c39b87` | 21.11 18:00 | Cosette | Inaltimea panoului Statistics | factorii de întindere 2:1, `docs/test_redimensionare.md` |
| `8eb495c` | 22.11 00:08 | Cosette | Screenshoturi scalari si redimensionari, … Pornirea acum e maximizata | `docs/test_scalare.md`, capturile reorganizate pe foldere, pornirea maximizată (`main.py`), `history.md` |

**Înălțimea panoului Statistics** (`ui/main_window.py`, `ui/style.py`):
- problema din „Observat pe 05.11” (Etapa 9): Statistics nu avea factor de întindere, așa că își păstra mereu înălțimea preferată, iar tot spațiul rămas mergea la circuit;
- circuitul și Statistics primesc acum factorii de întindere `CIRCUIT_STRETCH = 2` și `STATISTICS_STRETCH = 1`, deci spațiul vertical se împarte 2:1;
- la 1100 × 720, cu 5 qubiți, circuitul primește 355 px în loc de 272 px; la 100%, maximizat, încap toți cei 5 qubiți;
- la scalări mari (150%, 175% pe un ecran 1920 × 1080), ecranul nu ajunge pentru toți cei 5 qubiți, iar circuitul se derulează;
- documentat în `docs/test_redimensionare.md`.

**Testul la factori de scalare** (`docs/test_scalare.md`, nou; `main.py`):
- capturi pe Windows la 100%, 150% și 175% (200% nu e disponibil pe ecranul de test), cu fereastra maximizată și restaurată;
- textul și iconițele rămân clare la toate scalările, nimic nu se taie;
- problema găsită: fereastra pornea la 1100 × 720 fix, care nu încape pe 1920 × 1080 la 150% și nici pe 1366 × 768;
- corectura, în `main.py`: `window.resize(window.sizeHint())` în loc de `window.resize(1100, 720)` și `window.showMaximized()` în loc de `window.show()`.
  Fereastra pornește maximizată și revine la restaurare la dimensiunea calculată din conținut.

**Capturile** din `docs/capturi/` sunt organizate pe foldere: `redimensionare/`, `scalare/`, `raport_intermediar/`; `ierarhie_widgeturi.png` rămâne direct în `capturi/`.

**Verificare:** `test_logic.py` trece. Separat, fără fereastră vizibilă: înălțimile panourilor la 1100 × 720 și maximizat, cu 3 și cu 5 qubiți, la Normal și la Foarte mare; dimensiunea minimă a ferestrei (neschimbată), fără text tăiat; pornirea maximizată și restaurarea la `sizeHint()`.

**Observat, nereparat:** la textul „Foarte mare”, cifra din `QSpinBox`-ul „Qubiti” din toolbar nu se mai vede (Windows; vezi Figura 3 din raportul intermediar).
**Reparat în Etapa 13.**

**Fișiere atinse:** `ui/main_window.py`, `ui/style.py`, `main.py`, `docs/test_redimensionare.md`, `docs/test_scalare.md` (nou), `docs/capturi/` (reorganizat, capturi noi), `history.md`.
Mihai trebuie anunțat că `main.py` s-a schimbat și că task-urile „testele la scalare” și „înălțimea panoului Statistics” sunt făcute.

### Etapa 13 — Diacriticele și spinbox-ul „Qubiți” (26 noiembrie 2026, Cosette, commit `51d72cc`)

Lucru făcut cu Claude, peste commit-ul `8eb495c`. Ultimele două task-uri de cod ale Cosettei.

| Commit | Data | Autor | Mesaj | Ce conține |
| --- | --- | --- | --- | --- |
| `51d72cc` | 26.11 22:10 | Cosette | Taskuri Cosette finalizate | toate modificările descrise mai jos, plus `history.md` |

**Cifra din spinbox-ul „Qubiți”** (`ui/new_circuit_dialog.py`, `ui/main_window.py`):
- problema din Etapa 12: la textul „Foarte mare”, pe Windows, câmpul cu cifra avea lățimea 0, așa că se vedeau doar butoanele ˄ / ˅;
- cauza: în stilul `windows11`, butoanele spinbox-ului se lățesc odată cu înălțimea (deci cu fontul), dar `QSpinBox.sizeHint()` nu ține cont de asta;
- corectura: clasa nouă `QubitSpinBox` (derivată din `QSpinBox`) suprascrie `sizeHint()` și `minimumSizeHint()`.
  Află cu `style().subControlRect(..., SC_SpinBoxEditField)` cât loc rămâne pentru text și adaugă lățimea care lipsește pentru cifra maximă.
- aceeași clasă e folosită în toolbar și în dialogul „Circuit nou” (cu intervalul 1–5 și tooltip-ul într-un singur loc);
- câmpul cu cifra are acum 23 / 25 / 27 px la Normal / Mare / Foarte mare (înainte: 19 / 11 / 0 px).

**Diacritice în interfață, cu termenii din glosar:**
- toate textele pe care le vede utilizatorul: meniurile și acțiunile (Salvează, Ieșire, Anulează, Refă, Golește circuitul, Mărime text, Paletă pentru daltonism), eticheta „Qubiți:”, dialogurile (confirmări, Despre, erori de fișier), bara de stare;
- paleta: titlurile grupurilor („Porți pe un qubit”, „Porți controlate”, „Măsurare”) și descrierile porților din tooltip-uri, inclusiv Toffoli („Inversează qubitul țintă dacă ambii qubiți de control sunt |1⟩.”);
- dialogul „Circuit nou”: „Număr de qubiți”, „Stare inițială”, „Creează”, „Renunță”;
- ca interfața să nu amestece texte cu și fără diacritice, s-au schimbat și textele din fișierele colegilor:
  - Matei, `ui/circuit_view.py`: mesajele din bara de stare și tooltip-urile din circuit („Țintă”, „Starea inițială”);
  - Mihai, `ui/results_view.py`: tab-ul „Histogramă” și textul panoului gol;
  - Mihai, `circuit/circuit_model.py`: mesajele de validare și de fișier, plus numele pașilor de undo;
  - Mihai, `circuit/gate.py`: numele porții de măsurare devine „Măsurare”;
  - `test_logic.py`: cele două mesaje verificate exact au fost actualizate.
- comentariile, docstring-urile și formatul fișierului JSON au rămas neschimbate. `ValueError`-ul din `circuit/quantum_circuit.py` a rămas fără diacritice, pentru că nu ajunge în interfață (modelul validează înainte);
- `docs/glosar.md` are din nou diacritice (fuseseră scoase în Etapa 11), ca să fie scris exact ca interfața.

**Verificare:** `test_logic.py` 8/8, în mediul conda `piu` al Cosettei (PySide6 6.11, Python 3.12, Windows, stilul `windows11`). Separat, cu scripturi temporare care nu sunt în repository:
- lățimea câmpului spinbox-ului la toate cele trei mărimi de text, în toolbar și în dialog;
- capturi ale ferestrei și ale dialogului „Circuit nou” la „Foarte mare”, comparate cu cele de dinainte: layout-ul e același, iar cifra se vede;
- tooltip-urile paletei, cu diacritice.

**Fișiere atinse:** `ui/new_circuit_dialog.py`, `ui/main_window.py`, `ui/gate_palette.py`, `ui/circuit_view.py`, `ui/results_view.py`, `circuit/circuit_model.py`, `circuit/gate.py`, `test_logic.py`, `docs/glosar.md`, `history.md`.
Matei și Mihai trebuie anunțați că textele din fișierele lor au acum diacritice. Mesajele noi trebuie scrise tot cu diacritice.

### Etapa 14 — Task-urile rămase ale lui Mihai (3 decembrie 2026, commit `c444421`)

Lucru făcut de Mihai împreună cu Claude Code, peste commit-ul `51d72cc`: logarea, convențiile Qt în clasele vechi și documentarea.

| Commit | Data | Autor | Mesaj | Ce conține |
| --- | --- | --- | --- | --- |
| `c444421` | 03.12 16:37 | MihaiBandur | gata | toate modificările descrise mai jos, plus `circuit_corupt.json` (un fișier corupt pentru testarea deschiderii) |

**Convențiile Qt în clasele vechi** (`circuit/`, `simulation/`):
- getterii nu mai au prefixul `get`, iar datele claselor sunt private (`_nume`), citite prin getteri și schimbate prin `setX()`, ca în Qt (`text()` / `setText()`):

| Clasa | Înainte | Acum |
| --- | --- | --- |
| `Qubit` | `q.state`, `q.getState()`, `q.index` | `q.state()`, `q.setState()`, `q.index()` |
| `Gate` | `g.name`, `g.symbol`, `g.qubits`, `g.column`, `g.matrix`, `g.getMatrix()`; mutarea scria direct în `g.qubits` și `g.column` | `g.name()`, `g.symbol()`, `g.qubits()`, `g.column()`, `g.matrix()`, `g.setQubits()`, `g.setColumn()` |
| `MeasureGate` | `getProjectors()` | `projectors()` |
| `QuantumCircuit` | `c.qubits` (lista), `c.gates`, `c.getGates()`, parametrul `numColumns` (nefolosit), funcția `main()` goală | `c.qubitCount()`, `c.qubit(i)`, `c.gates()`; `numColumns` și `main()` scoase |
| `Matrix` | `m.values`, `m.rows`, `m.cols`, `Matrix.column(v)` | `m.values()`, `m.rowCount()`, `m.columnCount()`, `Matrix.fromColumn(v)` (ca `QColor.fromRgb()`) |
| `SimulationResult` | `getState()`, `getProbabilities()` | `state()`, `probabilities()` |

- `qubits()`, `gates()`, `values()` și `probabilities()` întorc copii, deci listele interne nu pot fi schimbate din afară.
- Comportamentul nu s-a schimbat. Constantele de clasă (`NAME`, `SYMBOL`, `ARITY`) au rămas.
- Apelurile au fost actualizate peste tot: modelul, simulatorul, testele și **`ui/circuit_view.py` (Matei)**: 31 de citiri de tipul `gate.symbol` → `gate.symbol()`, pe 22 de rânduri, fără altă schimbare. Docstring-ul lui `showRejectedGate` spune acum că primește un `Gate`.

**Logarea utilizării** (`circuit/usage_log.py`, nou; `main.py`; `circuit/circuit_model.py`):
- `UsageLog` (derivat din `QObject`) scrie un fișier text pentru fiecare sesiune, `logs/sesiune_AAAA-LL-ZZ_HH-MM-SS.log`, lângă `main.py`. Fișierele sunt ignorate de git (regula `*.log` exista deja în `.gitignore`).
- Doar ascultă semnalele: nu modifică circuitul și nu afișează nimic. Legăturile sunt în `main.connectUsageLog()`, la fel ca `connectModel()`.
- La fiecare Run scrie o linie cu timpul de construire, numărul de qubiți și de porți, erorile și anulările, de ex.
  `Simularea 1: timp de construire 16,2 s; qubiți: 3; porți: 2; erori: 1; anulări: 1`.
  - **timpul de construire:** de la prima acțiune asupra circuitului (modificare sau plasare respinsă) de după pornire sau de după simularea anterioară, până la Run.
    Include și încercările abandonate (de ex. Circuit nou), ca să măsoare tot timpul de lucru. Se măsoară cu `QElapsedTimer`;
  - **erori:** plasările și mutările respinse, din două surse: `CircuitView.placementError` (celulă ocupată, poartă care nu încape) și `CircuitModel.validationError` (restul).
    Fiecare eroare e numărată o singură dată, pentru că zona de circuit nu mai trimite cererea către model când o refuză;
  - **anulări:** câte Anulează au avut efect (cu ceva de anulat).
- Mai scrie: fiecare eroare și fiecare anulare / refacere, cu mesajul sau numele pasului; erorile de fișier; „Circuit nou”, „Fișier deschis”, „Fișier salvat”. La ieșire (`QApplication.aboutToQuit`) scrie totalurile sesiunii.
- Mesajele folosesc termenii din glosar (simulare, anulare, refacere), ca să poată fi citate în raport.
- Dacă folderul `logs/` nu poate fi creat, aplicația merge mai departe fără log (cu un mesaj în consolă).
- `CircuitModel`: semnalele noi `undone(text)` și `redone(text)`, emise doar când undo / redo chiar a avut loc, cu numele pasului (`QUndoStack.undoText()`).
  Înainte, o anulare nu se putea deosebi de orice altă modificare a circuitului.

**Documentarea:**
- `diagram.uml` (PlantUML), refăcut: diagrama de clase actuală, pe pachete (Qt, `ui`, `circuit`, `simulation`, `main.py`), cu semnalele și sloturile fiecărei clase, moștenirea din Qt, comenzile de undo, Toffoli, salvarea, dialogul „Circuit nou”, `QubitSpinBox`, `UsageLog` și o notă despre MVC.
- Diagramele de secvență (PlantUML), câte un fișier pentru fiecare scenariu:
  - `docs/secventa_plasare.puml`: plasarea unei porți, cu cele două ramuri de refuz (de zona de circuit și de model);
  - `docs/secventa_run.puml`: Run, simularea (porți unitare și măsurare) și afișarea rezultatelor;
  - `docs/secventa_salvare.puml`: salvarea, cu conexiunea directă prin care `_saveTo()` află rezultatul.
- **Imaginile diagramelor nu sunt generate:** pe calculatorul lui Mihai nu există Java, PlantUML sau Graphviz.
  Se pot genera cu extensia PlantUML din VS Code (are nevoie de Java) sau lipind conținutul fișierului pe plantuml.com.
- `docs/chestionar.md` (nou), pentru evaluarea cu utilizatori: modul de desfășurare, textul pentru participant (inclusiv ce înregistrează logul), date despre participant, 6 sarcini care se încheie fiecare cu Run (deci câte o linie „Simularea N” în log), fișa de observație, SUS tradus în română cu calculul scorului, 8 întrebări despre interfață, 4 întrebări deschise și tabelul de centralizare.
  - Răspunsurile așteptate la sarcini au fost verificate cu modelul și cu etichetele afișate (de ex. T2: stările 0 și 3, câte 50%; T4: starea 7, 100%).
  - PDF-ul cu cerințele nu e în repository, deci nu s-a putut verifica dacă cere alt format.

**Verificare:**
- `test_logic.py` 9/9. Teste noi:
  - „Logare”: fișierul sesiunii, rândurile în ordine, timpul de construire (măsurat peste o pauză de 0,15 s), simularea fără modificări, plasarea respinsă care pornește cronometrul, eroarea de fișier pe un singur rând, totalurile, `finish()` apelat de două ori;
  - în „Model”: `undone` / `redone` doar pentru pașii efectuați;
  - în „Matrici”: `values()` întoarce o copie.
- Separat, fără fereastră vizibilă, cu un script temporar care nu este în repository: fereastra reală, legată cu `connectModel` și `connectUsageLog`;
  plasarea H, CX, CCX și M prin zona de circuit; tooltip-ul CNOT; mutarea cu mouse-ul, inclusiv pe o celulă ocupată; poarta respinsă de model; ștergerea, undo / redo, Run.
  Capturile arată porțile, umbra mutării, linia clasică și histograma ca înainte, iar logul a numărat cele 3 erori din ambele surse.

**Observat, nereparat:**
- `ui/circuit_view.py` (Matei) are clasa `PlacedGate` (dataclass), nefolosită, iar comentariul de la `self._cells` spune că dicționarul conține `PlacedGate`; de fapt conține porțile modelului (`Gate`). Reparat în Etapa 15.
- Glosarul dă scurtătura Ctrl+Y pentru Refă, dar acțiunea folosește `QKeySequence.StandardKey.Redo`, care depinde de sistem (pe macOS este Cmd+Shift+Z).

**Fișiere atinse:** noi `circuit/usage_log.py`, `docs/chestionar.md`, `docs/secventa_plasare.puml`, `docs/secventa_run.puml`, `docs/secventa_salvare.puml`; modificate `circuit/qubit.py`, `circuit/gate.py`, `circuit/quantum_circuit.py`, `circuit/circuit_model.py`, `simulation/matrix.py`, `simulation/simulation_result.py`, `simulation/simulator.py`, `main.py`, `test_logic.py`, `ui/circuit_view.py`, `diagram.uml`, `history.md`.
Matei trebuie anunțat că porțile se citesc acum prin getteri (`gate.symbol()`, `gate.qubits()`, `gate.column()`) și că `ui/circuit_view.py` a fost actualizat. Cosette trebuie anunțată de `docs/chestionar.md`, apropiat de partea ei (evaluarea interfeței).

### Etapa 15 — Curățenia din zona de circuit (10 decembrie 2026, Matei, commit `afe5c45`)

Lucru făcut cu Claude Code, peste commit-ul `c444421`. Un task al lui Matei din „Ce a rămas de făcut”.

| Commit | Data | Autor | Mesaj | Ce conține |
| --- | --- | --- | --- | --- |
| `afe5c45` | 10.12 14:24 | mateimardare | facut curat la PlacedGate | modificările descrise mai jos, plus `.gitignore` și cele 6 capturi din `docs/capturi/raport_intermediar/` (`m1`–`m5`) |

**Matei — `PlacedGate`** (`ui/circuit_view.py`):
- ștearsă clasa nefolosită `PlacedGate` (dataclass), împreună cu importul `from dataclasses import dataclass`, care nu mai era folosit;
- comentariul de la `self._cells` spune acum ce conține de fapt: `(coloana, qubit) -> Gate`, câte o intrare pentru fiecare qubit atins de poartă;
  la `self._gates` s-a adăugat că sunt porțile modelului (`Gate`) și că la CX / CCX ținta e ultimul qubit (informația din docstring-ul clasei șterse).
- comportamentul nu s-a schimbat.

**Verificare:** `test_logic.py` 9/9; separat, fără fereastră vizibilă: fereastra reală legată cu `connectModel`, porțile H, CX și CCX plasate prin model,
`self._cells` conține câte o intrare `Gate` pentru fiecare qubit atins, iar fereastra se desenează.

**Fișiere atinse:** `ui/circuit_view.py`, `history.md`.
Matei trebuie anunțat că `PlacedGate` a fost scoasă din fișierul lui.

### Etapa 16 — Măsurarea cu qubit ancilă (10 decembrie 2026, commit `104d710`)

Lucru făcut cu Claude Code, peste commit-ul `afe5c45`. Măsurarea nu mai folosește proiectori, ci principiul măsurării amânate.

| Commit | Data | Autor | Mesaj | Ce conține |
| --- | --- | --- | --- | --- |
| `104d710` | 10.12 13:18 | mateimardare | poarta de masurare se comporta acum ca un qubit de ancila - tot implementare a portii cx dar cu M deasupra | Etapele 16 și 17 împreună; ora commit-ului e înaintea lui `afe5c45`, deși vine după el (ceasul calculatorului) |

**Cum se simulează măsurarea** (`simulation/simulator.py`, `circuit/gate.py`):
- fiecare poartă M primește în simulare un qubit ancilă nou, pornit din |0⟩; măsurarea este un CNOT de la qubitul măsurat la ancilă, care copiază rezultatul în ancilă;
- matricea lui `MeasureGate` este acum acest CNOT (baza |qubit, ancilă⟩); `projectors()` a fost scoasă;
- ancilele se pun în vectorul de stare după qubiții circuitului, în ordinea măsurărilor (după pas, apoi după qubit);
- toate operațiile sunt unitare: nu mai există ramuri, iar starea finală este mereu un singur vector, cu qubiții și ancilele;
- probabilitățile din `resultsReady` sunt tot ale qubiților circuitului (suma peste valorile ancilelor), deci histograma, tabelul și formatul semnalului nu s-au schimbat;
- `SimulationResult.state()` nu mai întoarce niciodată `None`: dă vectorul cu ancile. `ancillaCount()` este nou. `Simulator.measure(state, gate, ancilla)` întoarce o singură stare;
- porțile se aplică direct pe vectorul de stare (`_apply`), fără matricea completă 2^n × 2^n; `_expand` și `_expandSingle` au fost scoase.
  Cu 5 qubiți, 5 măsurări și 500 de porți Toffoli, Run durează circa 0,08 s (simulatorul vechi: circa 2,5 s, din cauza celor 32 de ramuri).

**Limita măsurărilor** (`circuit/quantum_circuit.py`, `circuit/circuit_model.py`):
- `MAX_MEASUREMENTS = 5`: fiecare ancilă dublează vectorul de stare (5 qubiți + 5 ancile = 1024 de amplitudini);
- `QuantumCircuit.measurementCount()` este nouă; `addGate` refuză a 6-a măsurare;
- modelul respinge a 6-a poartă M cu `validationError` („Circuitul poate avea cel mult 5 măsurări.”), deci poarta e evidențiată cu roșu și mesajul apare în bara de stare; mutarea unei măsurări existente este permisă;
- un fișier cu mai mult de 5 măsurări este respins la deschidere („circuitul are mai mult de 5 măsurări.”).

**Ce nu s-a schimbat:** ancilele nu apar în zona de circuit (linia clasică rămâne reprezentarea măsurării), iar rezultatul nu este eșantionat: simularea dă distribuția exactă.

**Documentație:** `diagram.uml` (`MeasureGate`, `Simulator`, `SimulationResult`, `QuantumCircuit`), `docs/secventa_run.puml` (ancilele și suma peste ele), `docs/glosar.md` (termenul „ancilă” și limita măsurărilor).

**Verificare:**
- `test_logic.py` 10/10. Test nou, „Măsurarea cu ancile”: valorile ancilelor din vectorul final (H, M; H, M, H; două măsurări la rând; perechea Bell măsurată, cu ordinea ancilelor), limita în circuit, în model (inclusiv mutarea) și la deschiderea unui fișier;
  din „Simulator” s-au scos verificările `state() is None` / `is not None`, care nu mai au sens;
- 300 de circuite aleatoare (1–5 qubiți, toate porțile, până la 5 măsurări): probabilitățile sunt identice cu cele ale simulatorului vechi, de la `c444421`;
- fereastra reală, fără să fie afișată: a 6-a măsurare este respinsă cu mesajul din bara de stare și celula roșie; Run dă 50/50 pentru H urmat de M.

**Fișiere atinse:** `simulation/simulator.py`, `simulation/simulation_result.py`, `circuit/gate.py`, `circuit/quantum_circuit.py`, `circuit/circuit_model.py`, `test_logic.py`, `diagram.uml`, `docs/secventa_run.puml`, `docs/glosar.md`, `history.md`.
Cosette trebuie anunțată de termenul nou din glosar.

### Etapa 17 — Eticheta ancilei în zona de circuit (10 decembrie 2026, commit `104d710`)

Lucru făcut cu Claude Code: varianta cea mai mică de afișare a ancilelor din Etapa 16 (fără fire separate și fără biții măsurați în rezultate).

**Zona de circuit** (`ui/circuit_view.py`, secțiunea lui Matei din `ui/style.py`):
- sub fiecare măsurare plasată apare ancila ei: „a0”, „a1”…, cu fontul etichetelor qubiților (deci cel puțin 10 pt) și culoarea textului;
- ancilele sunt numerotate în aceeași ordine ca în simulator (după pas, apoi după qubit), în `setCircuit()` (`self._ancillas`, poarta → indice); după o mutare sau o ștergere, numerotarea se reface singură;
- tooltip-ul măsurării are un rând nou: „Rezultatul se copiază în ancila aN.”;
- poarta „fantomă” (previzualizarea plasării sau a mutării) nu are etichetă, pentru că ancila ei nu este încă hotărâtă;
- constantă nouă: `CIRCUIT_ANCILLA_GAP` (distanța dintre poartă și etichetă).

**Verificare:** `test_logic.py` 10/10; fereastra reală, fără să fie afișată, cu 4 măsurări în ordine amestecată: numerotarea, tooltip-ul și renumerotarea după o mutare;
capturi la textul Normal și Foarte mare; pe ultimul qubit, eticheta încape în înălțimea zonei de circuit la ambele mărimi.

**Fișiere atinse:** `ui/circuit_view.py`, `ui/style.py`, `docs/glosar.md`, `history.md`.
Matei trebuie anunțat de eticheta nouă din zona de circuit.

### Etapa 18 — Biții măsurați în Statistics (10 decembrie 2026, commit `bfff6f2`)

Lucru făcut cu Claude Code, peste commit-ul `104d710`. După Etapa 16, măsurarea nu schimba nimic în Statistics:
o măsurare la finalul circuitului nu modifică probabilitățile qubiților, iar ancilele erau sumate. Acum rezultatele arată și biții măsurați.

**Simularea și modelul** (`simulation/simulator.py`, `simulation/simulation_result.py`, `circuit/circuit_model.py`, `main.py`):
- rezultatul are trei distribuții: `probabilities()` (qubiții, ca înainte), `measurementProbabilities()` (biții măsurați, cu a0 primul; `{}` fără măsurări)
  și `jointProbabilities()` (combinațiile qubiți + ancile cu probabilitate nenulă, `[(biți qubiți, biți ancile, probabilitate)]`);
- semnalul are acum trei argumente: `resultsReady(probabilities, measurements, joint)`; legătura cu logarea din `main.py` le acceptă pe toate.

**Statistics** (`ui/results_view.py`, partea Cosettei):
- pe rândul tab-urilor apare comutatorul histogramei, „Qubiți” / „Biți măsurați” (implicit „Qubiți”), doar pe tab-ul Histogramă și doar când circuitul are măsurări;
- „Biți măsurați” arată distribuția ancilelor, în hexa, cu a0 bitul cel mai puțin semnificativ (ca la qubiți);
- tabelul are, cu măsurări, o coloană în plus, „Biți măsurați a(m-1)…a0”, și câte un rând pentru fiecare combinație qubiți + biți măsurați cu probabilitate nenulă;
- fără măsurări, panoul arată exact ca înainte.

**Verificare până acum:** `test_logic.py` 10/10; prin model, H, M, H pe q0 dă biții măsurați 50/50 și 4 combinații de câte 25%.

**De făcut în etapa aceasta:**
- verificarea panoului în fereastră (capturi cu cele două moduri ale histogramei și cu tabelul);
- teste pentru distribuțiile noi; în `test_logic.py`, conexiunile la `resultsReady` au încă un singur argument (merg doar pentru că PySide ignoră argumentele în plus);
- documentația: `diagram.uml` (`resultsReady`, `setResults`, `SimulationResult`), `docs/secventa_run.puml`, termenul „biți măsurați” în `docs/glosar.md`.

**Fișiere atinse până acum:** `simulation/simulator.py`, `simulation/simulation_result.py`, `circuit/circuit_model.py`, `main.py`, `ui/results_view.py`, `history.md`.
Cosette trebuie anunțată: `ui/results_view.py` are comutatorul nou și coloana nouă din tabel.

### Etapa 19 — Pregătirea pentru raportul final (12 decembrie 2026, Cosette)

Lucru făcut cu Claude: ultimele corecturi, capturile pentru raportul final și curățenia din repository.

| Commit | Data | Autor | Mesaj | Ce conține |
| --- | --- | --- | --- | --- |
| `d3b1ee7` | 12.12 10:29 | Cosette | Contrast mai bun la porti, Ctrl+Q pentru Iesire, diagrama ierarhiei corectata | contrastul, scurtătura și `docs/ierarhie_widgeturi.dot` |
| `d4150ec` | 12.12 | Cosette | Histograma la text mare, capturi pentru raportul final, curatenie | histograma, capturile, curățenia, documentele |
| necomis | 12.12 | Cosette | – | comentariile din cod, `README.md`, corectura din `docs/secventa_run.puml` |

**Contrastul porților** (`ui/style.py`, `ui/gate_palette.py`):
- textul alb avea 3,3:1 pe albastru, 2,6:1 pe verde și 3,7:1 pe gri, iar în paleta pentru daltonism 2,25:1 pe portocaliu; recomandarea WCAG e de cel puțin 4,5:1;
- culorile porților din paleta normală sunt mai închise (cel puțin 4,7:1);
- în paleta pentru daltonism portocaliul Okabe-Ito rămâne, dar CX și CCX au text negru (9,3:1), prin culoarea nouă `gate_controlled_text`.

**Scurtătura pentru Ieșire** (`ui/main_window.py`): Ctrl+Q, scris explicit, pentru că `QKeySequence.StandardKey.Quit` nu are nicio tastă pe Windows.

**Axa histogramei** (`ui/results_view.py`, Mihai):
- la „Foarte mare”, pe un ecran la 150%, valorile 25%, 50% și 75% se suprapuneau;
- când nu au loc, axa arată acum doar 0%, 50% și 100% (calculat în `_relayout()` din înălțimea textului);
- pe ecrane mici la „Foarte mare”, partea de jos a histogramei se vede în continuare prin derulare.

**Diagrama ierarhiei** (`docs/ierarhie_widgeturi.dot`): din `53b07ed`, fișierul conținea din greșeală codul din `ui/results_view.py`. Conține acum sursa Graphviz actuală.
Imaginea `docs/capturi/ierarhie_widgeturi.png` este încă cea veche și trebuie generată din nou.

**Capturile pentru raportul final** (`docs/capturi/raport_final/`): 14 imagini, făcute pe aplicația reală, pe Windows la 150%, cu diacritice și culorile noi:
- 01–08, partea Cosettei și a lui Mihai: fereastra, tabelul, tooltip-ul din paletă, daltonism cu text mare, „Circuit nou”, confirmarea la închidere, fișierul corupt, dimensiunea minimă;
- 09–14, partea lui Matei: circuitul cu măsurare, poarta fantomă, drag & drop, poarta respinsă, tooltip-ul din circuit, barele de derulare;
- refăcute și `redimensionare_5qubiti_dupa.png` și `redimensionare_minim_5qubiti.png`; `scalare/` a rămas din Etapa 12, cu textele și culorile de atunci.

**Curățenia:**
- șters `docs/capturi/raport_intermediar/` (raportul intermediar e predat). Două imagini „înainte” au fost păstrate în `docs/capturi/redimensionare/`: `maximizat_150_inainte.png` și `spinbox_foarte_mare_inainte.png`;
- `circuit_corupt.json` mutat din rădăcină în `docs/exemple/`; e folosit la demonstrarea mesajului de eroare;
- `requirements.txt` conține doar PySide6, fără exemplele comentate.

**Comentariile din cod** (toate fișierele Python):
- scoase nota pentru agenții AI (Etapa 6), docstring-urile și comentariile lungi; au rămas doar cele necesare, de cel mult 3–4 cuvinte, fără diacritice. Comentariile noi se scriu la fel;
- codul nu s-a schimbat: structura lui (AST) a fost comparată automat înainte și după, pentru fiecare fișier.

**Documente:** `README.md` scris (descriere, instalare, exemplu, structură, echipă); `docs/secventa_run.puml` folosește textul real din log („Simularea N”); `docs/test_redimensionare.md` are dimensiunile minime măsurate din nou pe Windows și un al treilea test, pentru textul „Foarte mare”.

**Verificare:** `test_logic.py` 9/9, în mediul conda `piu`. Capturile au fost verificate una câte una; plasarea prin drag & drop și respingerea pe o celulă ocupată au fost făcute cu mouse-ul, în aplicația reală.

**Fișiere atinse:** `ui/style.py`, `ui/gate_palette.py`, `ui/main_window.py`, `ui/results_view.py`, `requirements.txt`, `docs/`, `history.md`.
Mihai trebuie anunțat de axa histogramei, iar Matei de capturile 09–14.

---

## Push-uri și pull-uri

Git nu păstrează pe server cine și când a făcut push. Tabelul vine din reflog-ul copiei locale a lui Mihai.
Pentru commit-urile colegilor, push-ul lor a avut loc între data commit-ului și pull-ul în care apar.

| Data | Operație | `main` după operație | Ce a adus |
| --- | --- | --- | --- |
| 08.10 12:26 | clone de pe GitHub | `3bbcaf4` | `f8b0922`, `3bbcaf4` |
| 08.10 12:56 | **push** (Mihai) | `36e30cd` | trimite pe GitHub „version 0.1” |
| 08.10 13:12 | pull | `554486b` | `3051bd8`, `ff526d4` (Matei), `554486b` (Cosette) |
| 15.10 12:07 | pull | `0f1ca56` | `7a6c2c2`, `e93b54d`, `0916772`, `0f1ca56` (Matei, 10.10) |
| 15.10 12:22 | pull | `7f738a6` | `7f738a6` (Cosette) |
| 15.10 12:39 | pull | `6935e19` | `52fec05`, `6935e19` (Cosette) |
| 15.10 13:23 | pull | `de3eff3` | `6489b18`, `de3eff3` (Cosette) |
| 22.10 12:08 | pull | `02d37b2` | `02d37b2` (Matei) |
| 24.10 17:17 | **push** (Mihai) | `0c2e97d` | trimite pe GitHub Etapa 5 („MVC implemented”) |
| 29.10 12:29 | **push** (Mihai) | `05c3593` | trimite pe GitHub Etapa 6 („history.md updated”) |
| 04.11 20:35 | **push** (Mihai) | `c39b602` | trimite pe GitHub Etapa 7 („histogram”) |
| 05.11 12:16 | pull | `c1725c3` | `c1725c3` (Matei, Toffoli) |
| 05.11 13:07 | **push** (Mihai) | `56cab01` | trimite pe GitHub Etapa 9 („save updated”) |
| 21.11 17:16 | pull | `d13bc79` | `53b07ed` (Cosette), `a1459e7` (Matei), `3d870c8`, `8730de8`, `d13bc79` (Cosette) |
| 22.11 10:56 | pull | `8eb495c` | `5c39b87`, `8eb495c` (Cosette) |
| 03.12 12:22 | pull | `51d72cc` | `51d72cc` (Cosette) |
| 10.12 14:20 | pull (Matei) | `c444421` | `c444421` (Mihai, Etapa 14) |
| 10.12 14:24 | **push** (Matei) | `afe5c45` | trimite pe GitHub Etapa 15 („facut curat la PlacedGate”) |

Toate pull-urile au fost fast-forward. Rândurile din 10.12 vin din reflog-ul copiei lui Matei.
La 13.12.2026, `origin/main` este la `6e33e27`, iar `main` local are în plus `104d710`, `bfff6f2` (Etapele 16–18) și merge-ul cu `origin/main`, netrimise.

---

## Unde se află lucrurile acum

| Fișier | Rol |
| --- | --- |
| `main.py` | pornește aplicația (maximizată), leagă modelul de interfață (`connectModel`) și logarea (`connectUsageLog`) |
| `circuit/circuit_model.py` | modelul MVC: semnale, comenzi, validare, undo/redo (cu `undone` / `redone`), Run, salvarea și încărcarea (formatul fișierului) |
| `circuit/usage_log.py` | logarea utilizării pentru evaluare: timpul de construire, erorile, anulările; un fișier pe sesiune |
| `circuit/quantum_circuit.py`, `circuit/qubit.py`, `circuit/gate.py` | structura circuitului, porțile și `GATE_TYPES` (inclusiv Toffoli), limitele de qubiți, de pași și de măsurări; getteri în stil Qt |
| `simulation/` | `Matrix`, `Simulator` (vectori de stare, porți pe oricâți qubiți aplicate direct pe vector, măsurare cu câte un qubit ancilă), `SimulationResult` (distribuția qubiților, a biților măsurați și combinațiile lor) |
| `ui/main_window.py` | fereastra principală: meniuri, toolbar, dialoguri, bara de stare |
| `ui/new_circuit_dialog.py` | dialogul „Circuit nou” (`QFormLayout`) și `QubitSpinBox`, folosit și în toolbar |
| `ui/gate_palette.py` | paleta de porți, `GATE_MIME_TYPE`, `PALETTE_GATES` |
| `ui/circuit_view.py` | zona de circuit (desenare, plasare, mutare, ștergere, simbolul de măsurare, linia clasică) |
| `ui/results_view.py` | panoul Statistics: histograma (qubiții sau biții măsurați) și tabelul de rezultate |
| `ui/svg_icons.py`, `ui/icons/` | iconițele SVG ale acțiunilor, desenate vectorial |
| `ui/style.py` | ghidul de stil (culori, fonturi, spațieri, stiluri de desenare) |
| `docs/` | glosarul, testul de redimensionare, testul de scalare, diagrama ierarhiei de widget-uri, chestionarul de evaluare, diagramele de secvență (`secventa_*.puml`); capturile în `docs/capturi/` (`raport_final/`, `redimensionare/`, `scalare/`); un fișier corupt pentru demonstrație în `docs/exemple/` |
| `diagram.uml` | diagrama de clase (PlantUML), refăcută în Etapa 14 după codul actual |
| `logs/` | fișierele de log ale sesiunilor (create la rulare, nu sunt în git) |
| `test_logic.py` | testele logicii și ale modelului (`python test_logic.py`) |

Contractele dintre componente (semnale, sloturi) se văd în `diagram.uml` și în `main.py`. Descrierile lungi din docstring-uri au fost scoase în Etapa 19; se găsesc în istoricul git, la `d4150ec`.

Mediul de lucru: aplicația și testele se rulează cu `.venv` din proiect (PySide6 6.12, Python 3.14), de ex. `.venv/bin/python test_logic.py`.
Python-ul de sistem nu are PySide6, iar `numpy` nu este o dependență a proiectului.

---

## Ce a rămas de făcut

- **Mihai:**
  - ~~logarea~~, ~~convențiile Qt în clasele vechi~~, ~~UML actualizat, diagrama de secvență, chestionarul~~: făcute în Etapa 14;
  - imaginile diagramelor pentru raport, din `diagram.uml` și `docs/secventa_*.puml` (nu s-au putut genera pe calculatorul lui Mihai);
  - ~~testele la scalare~~, ~~înălțimea panoului Statistics~~: preluate și făcute de Cosette în Etapa 12.
- **Matei:**
  - ~~porțile în coordonate locale~~, ~~tooltip pe circuit~~, ~~evidențierea porții din `validationError`~~: făcute în Etapa 10;
  - de verificat în PDF dacă se cer și alte stiluri `QPen` decât `DashLine`, `RoundCap`, `RoundJoin` și linia dublă;
  - ~~de hotărât ce se face cu `ui/circuit_ui.py`~~: șters în `d13bc79`;
  - ~~de șters clasa nefolosită `PlacedGate` din `ui/circuit_view.py` și de corectat comentariul de la `self._cells`~~: făcut în Etapa 15.
- **Cosette:**
  - ~~diacritice în textele din interfață, ca în glosar~~: făcute în Etapa 13;
  - justificarea designului în raport;
  - ~~refacerea testului de redimensionare după integrare~~: făcută în Etapa 11; problema din 04.11 (titlul „Porti pe un qubit” tăiat la circa 800 px) nu mai apare;
  - ~~cifra din spinbox-ul „Qubiti” nu se vede la textul „Foarte mare”~~: reparată în Etapa 13;
  - ~~capturile pentru raportul final~~: făcute în Etapa 19;
  - imaginea `docs/capturi/ierarhie_widgeturi.png`, de generat din `docs/ierarhie_widgeturi.dot`;
  - dacă PDF-ul cere mai multe dialoguri cu `QFormLayout`, un candidat este „Preferințe” (mărimea textului, paleta pentru daltonism).
- **Etapa 18:** verificarea în fereastră, testele și documentația, vezi lista din etapă; apoi `git push` pentru merge.
- **Toți:**
  - evaluarea cu utilizatori după `docs/chestionar.md` și centralizarea rezultatelor din loguri și chestionare;
  - câte un branch pentru fiecare persoană (acum toată lumea lucrează pe `main`) și șablonul raportului.

---

## Cum se actualizează acest fișier

- După fiecare commit sau push, adaugă un rând în etapa curentă: hash, dată, autor, mesaj și **ce conține de fapt**.
- O etapă nouă începe când se schimbă direcția lucrului, de exemplu „Histograma”.
- Când modificările necomise ale unei etape ajung într-un commit, trece hash-ul lui în titlul etapei și scoate mențiunea „necomis”.
- Actualizează secțiunea „Pe scurt” când se schimbă ce funcționează sau ce lipsește.
- **Pentru agenți AI:**
  - citește întâi „Pe scurt” și ultima etapă;
  - verifică apoi ce s-a schimbat după ultimul hash menționat aici, cu `git log <hash>..HEAD`;
  - nu considera adevărat ce scrie aici fără să verifici în cod.
