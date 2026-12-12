# Testul de redimensionare a ferestrei

## Metoda

Fereastra a fost micsorata pana la dimensiunea minima permisa, la fiecare dintre cele trei marimi de text din meniul View (Normal, Mare, Foarte mare).
La fiecare pas s-a verificat:

- daca apare text trunchiat;
- daca se suprapun widget-uri;
- daca dispar panouri sau actiuni din toolbar.

## Primul test: paleta de porti

Stadiu testat: fereastra principala cu paleta de porti; zona de circuit si histograma erau inca provizorii.

| Marime text | Dimensiune minima | Problema gasita |
| --- | --- | --- |
| Normal | 573 × 506 px | – |
| Mare | 596 × 517 px | – |
| Foarte mare | 608 × 531 px (inainte) | titlurile grupurilor din paleta sunt taiate („Porti pe un qub…”) |
| Foarte mare | 626 × 531 px (dupa) | – |

Capturi: `capturi/redimensionare/redimensionare_inainte.png` si `capturi/redimensionare/redimensionare_dupa.png`.

**Cauza.** Panoul paletei avea politica de dimensiune `Fixed` si o latime minima fixa, setata cu `setMinimumWidth(160)`.
O latime minima setata explicit inlocuieste minimul pe care layout-ul il calculeaza din continut.
Cand textul a crescut, panoul a ramas la 160 px, iar etichetele au fost taiate.
Este aceeasi situatie ca exemplul din curs cu butonul taiat de `setFixedWidth`.

**Corectura.**

- politica orizontala a panoului a devenit `Preferred`;
- latimea minima fixa a fost eliminata, iar minimul se calculeaza acum din continut (`minimumSizeHint()`);
- spatiul liber merge in continuare la zona de circuit, care are factor de intindere 1.

## Al doilea test: aplicatia integrata

Stadiu testat: toate panourile reale (paleta cu Toffoli, zona de circuit, histograma si tabelul), cu 3 si cu 5 qubiti.

| Marime text | Dimensiune minima | Text taiat | Zona de circuit la minim |
| --- | --- | --- | --- |
| Normal | 565 × 516 px | – | 380 × 163 px |
| Mare | 587 × 524 px | – | 380 × 159 px |
| Foarte mare | 617 × 559 px | – | 380 × 177 px |

Capturi: `capturi/redimensionare/redimensionare_minim_5qubiti.png` (minim, text Foarte mare) si `capturi/redimensionare/redimensionare_pornire_5qubiti.png` (fereastra de 1100 × 720 px, inainte de corectura).

**Rezultate.**

- Nu apare text taiat si nu se suprapun widget-uri la nicio marime de text; paleta isi pastreaza latimea calculata din continut (117, 139, respectiv 169 px).
- Circuitul si histograma nu se taie: cand nu incap, apar bare de derulare (zona de circuit si histograma cu 32 de stari).
- La dimensiunea minima, zona de circuit arata doar circa doi qubiti, restul se vad prin derulare.
- La fereastra de 1100 × 720 px, cu 5 qubiti, zona de circuit primeste 272 px in inaltime, desi are nevoie de 382 px; q4 se vede doar prin derulare. Cauza: panoul Statistics isi pastreaza mereu inaltimea preferata (circa 284 px), chiar si cand histograma are spatiu liber.

**Corectura.**

- panoul Statistics nu avea factor de intindere, asa ca layout-ul ii pastra mereu inaltimea preferata, iar tot spatiul ramas mergea la circuit;
- zona de circuit si panoul Statistics primesc acum factorii de intindere 2 si 1 (`addWidget(..., stretch)`), deci spatiul vertical se imparte 2:1 intre ele;
- la fereastra de 1100 × 720 px, cu 5 qubiti, zona de circuit primeste acum 355 px in loc de 272 px;
- la scalarea 100%, cu fereastra maximizata, se vad toti cei 5 qubiti si histograma, fara derulare;
- la scalarea 150%, cu fereastra maximizata, panoul Statistics scade de la circa 400 px la circa 255 px pe ecran, iar zona de circuit primeste diferenta; spatiul ecranului nu ajunge insa pentru toti cei 5 qubiti, iar circuitul se deruleaza (vezi testul de scalare);
- dimensiunea minima a ferestrei a ramas aceeasi, iar textul nu se taie la nicio marime.

Capturi, fereastra maximizata la 150%: `capturi/redimensionare/maximizat_150_inainte.png` (inainte, cu 3 qubiti) si `capturi/redimensionare/redimensionare_5qubiti_dupa.png` (dupa); la 100%: `capturi/scalare/maximizat_100.png`.

## Al treilea test: textul Foarte mare

Doua probleme gasite pe Windows la textul Foarte mare, cu fereastra maximizata la scalarea 150%:

- cifra din campul „Qubiti” nu se vedea: butoanele se latesc odata cu fontul, dar `QSpinBox.sizeHint()` nu tine cont de asta. Corectura: clasa `QubitSpinBox` adauga in `sizeHint()` latimea care lipseste;
- valorile de pe axa histogramei (25%, 50%, 75%) se suprapuneau, pentru ca erau mereu cinci, oricat de mare era textul. Corectura: cand nu incap, axa arata doar 0%, 50% si 100%.

Capturi: `capturi/redimensionare/spinbox_foarte_mare_inainte.png` (inainte) si `capturi/raport_final/04_daltonism_text_mare.png` (dupa).

## Concluzie

Dimensiunea minima a ferestrei nu se fixeaza manual cu o valoare constanta: ea rezulta din `minimumSizeHint()`-ul panourilor si se adapteaza la marimea textului (intre 565 × 516 si 617 × 559 px, masurat pe Windows, cu 5 qubiti).
Fereastra porneste maximizata, iar la restaurare revine la dimensiunea calculata din continut (`sizeHint()`).

Spatiul vertical se imparte 2:1 intre zona de circuit si panoul Statistics.