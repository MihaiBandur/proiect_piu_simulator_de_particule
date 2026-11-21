# Testul la factori de scalare

## Metoda

Aplicatia a fost rulata pe un ecran 1920 × 1080, cu scalarea Windows (Settings > Display > Scale) la 100%, 150% si 175%, cea mai mare valoare oferita de Windows pentru acest ecran.
La fiecare scalare s-a verificat:

- cu fereastra maximizata si un circuit cu 5 qubiti (H pe q0, CX intre q0 si q1, apoi Run): daca textul, iconitele si portile sunt clare si daca se taie ceva;
- cu fereastra restaurata (butonul din mijloc, de langa X): daca fereastra incape pe ecran.

## Claritatea textului si a iconitelor

| Scalare | Iconite din toolbar | Text |
| --- | --- | --- |
| 100% | 16 px logici = 16 px reali | minim 10 pt |
| 150% | 16 px logici = 24 px reali | minim 10 pt |
| 175% | 16 px logici = 28 px reali | minim 10 pt |

- Iconitele sunt fisiere SVG, desenate vectorial la rezolutia reala a ecranului, deci nu se pixelizeaza.
- Textul pastreaza minimul de 10 pt si creste odata cu scalarea, la fel de clar.
- Nu apare text taiat la niciun factor de scalare.

Captura: `capturi/scalare/scalare_zoom_100_vs_175.png` (aceeasi zona a ferestrei la 100%, marita, si la 175%, din capturile `maximizat_100.png` si `maximizat_175.png`).

## Rezultate pe ecranul de test (1920 × 1080)

| Scalare | Spatiu disponibil (px logici) | Maximizat: qubiti vizibili | Restaurat: incape pe ecran |
| --- | --- | --- | --- |
| 100% | 1920 × 1032 | 5 din 5 | da |
| 150% | 1280 × 672 | 4 din 5 (q4 prin derulare) | nu, iese sub bara de activitati |
| 175% | 1097 × 569 | 3 din 5 (q3, q4 prin derulare) | nu, iese sub bara de activitati |

Capturi: `capturi/scalare/maximizat_100.png`, `maximizat_150.png`, `maximizat_175.png`, `restaurat_100.png`, `restaurat_150.png`, `restaurat_175.png`.

- La 150% si 175%, cu fereastra maximizata, circuitul cu 5 qubiti nu incape in intregime: layout-ul ii da deja tot spatiul posibil (panoul Statistics este la inaltimea minima), dar ecranul este prea mic. Circuitul se deruleaza, fara sa se taie.

## Problema gasita: dimensiunea de pornire

Fereastra pornea la o dimensiune fixa, 1100 × 720 px logici, indiferent de ecran.
Calculat pentru ecrane obisnuite:

| Ecran | Scalare | Incape fereastra de 1100 × 720? |
| --- | --- | --- |
| 1366 × 768 | 100% | nu |
| 1920 × 1080 | 100%, 125% | da |
| 1920 × 1080 | 150% | nu |
| 2560 × 1440 | pana la 150% | da |

Pe ecranul de test, la 150%, fereastra de pornire iesea sub bara de activitati.
Este situatia din curs (C3): la proiectarea interfetei trebuie tinut cont de dimensiunea si de rezolutia display-ului.

## Corectura

- fereastra porneste maximizata (`showMaximized()`), deci incape pe ecran la orice rezolutie si scalare;
- la restaurare, fereastra revine la dimensiunea calculata din continut (`resize(window.sizeHint())`), in locul valorii fixe 1100 × 720;
- la 150% si 175%, fereastra restaurata depaseste putin inaltimea ecranului (vezi capturile `restaurat_150.png` si `restaurat_175.png`); utilizatorul ajunge in aceasta situatie doar daca apasa el butonul de restaurare.

## Concluzie

Textul si iconitele raman clare la toti factorii de scalare, iar nimic nu se taie.
Fereastra porneste maximizata, astfel incat incape pe orice ecran; la scalari mari, circuitul cu 5 qubiti se deruleaza in loc sa fie taiat.
