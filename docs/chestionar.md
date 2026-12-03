# Chestionar de evaluare a interfeței

Evaluarea are trei surse de date pentru fiecare participant:

1. **logul aplicației** (`logs/sesiune_….log`): timpul de construire a circuitului, numărul de erori și numărul de anulări, pentru fiecare simulare;
2. **fișa de observație**, completată de evaluator în timpul sarcinilor (partea B);
3. **chestionarul**, completat de participant după sarcini (părțile C, D și E).

Termenii sunt cei din [glosar](glosar.md), la fel ca în interfață.

---

## Pentru evaluator: cum se desfășoară o sesiune

- **Durata:** aproximativ 20 de minute pentru fiecare participant.
- **Participanți:** 5–8 studenți. Fiecare primește un cod (P1, P2, …); numele nu se trec nicăieri.
- **Pregătire:** pornește aplicația din nou pentru fiecare participant (`python main.py`), ca fiecare să aibă propriul fișier de log.
  După sesiune, redenumește fișierul din `logs/` cu codul participantului, de ex. `P3_sesiune_2026-12-10_14-02-11.log`.
- **În timpul sarcinilor:** citește sarcina cu voce tare și nu ajuta participantul. Dacă se blochează mai mult de 2 minute, poți da un indiciu; notează-l pe fișă.
- **Logul și sarcinile:** fiecare sarcină din partea B se încheie cu Run, deci fiecare sarcină are o linie „Simularea N” în log.
  Pe fișă notează numărul simulării la care s-a încheiat sarcina. Dacă participantul apasă Run de mai multe ori în aceeași sarcină, adună timpii, erorile și anulările din toate liniile sarcinii.

### Ce înregistrează aplicația

Un exemplu de log:

```text
2026-12-10 14:02:11  Sesiune pornită
2026-12-10 14:02:17  Eroare: Celula este ocupată de altă poartă.
2026-12-10 14:02:20  Anulare: Plasează poarta Hadamard
2026-12-10 14:02:31  Simularea 1: timp de construire 16,2 s; qubiți: 3; porți: 2; erori: 1; anulări: 1
2026-12-10 14:21:40  Sesiune încheiată după 19 min 29 s: simulări: 7; erori: 4; erori de fișier: 0; anulări: 3; refaceri: 1
```

- **timp de construire:** de la prima acțiune asupra circuitului (o modificare sau o plasare respinsă) de după simularea anterioară, până la Run;
- **erori:** plasările și mutările respinse în același interval (celulă ocupată, poartă care nu încape, qubiți greșiți);
- **anulări:** de câte ori s-a folosit Anulează în același interval.

---

## Text pentru participant (se citește înainte de început)

> Mulțumim că ne ajuți! Testăm **aplicația**, nu pe tine: dacă ceva nu merge, e o problemă a interfeței și ne ajută să o găsim.
> Vei face câteva sarcini scurte în aplicație, apoi vei completa un chestionar.
> În timpul sarcinilor, aplicația notează într-un fișier pe acest calculator ora fiecărei simulări, timpul de construire a circuitului, erorile de plasare și de câte ori ai folosit Anulează / Refă.
> Nu se înregistrează numele tău și nici alte date personale. Te poți opri oricând.

---

## Partea A — Despre tine

| Nr. | Întrebare | Răspuns |
| --- | --- | --- |
| A1 | Anul de studiu și specializarea | |
| A2 | Cât de familiar ești cu calculul cuantic? (1 = deloc, 5 = foarte) | 1 2 3 4 5 |
| A3 | Ai mai folosit IBM Quantum Composer sau alt simulator de circuite cuantice? Dacă da, care? | Da / Nu: |
| A4 | Cât de des folosești aplicații în care tragi elemente cu mouse-ul (editoare grafice, diagrame)? | niciodată / rar / des |

---

## Partea B — Sarcini (fișa de observație a evaluatorului)

Fiecare sarcină pornește de la circuitul lăsat de sarcina anterioară, cu excepția celor care cer un circuit nou.

| Nr. | Sarcina (citită participantului) | Reușită dacă |
| --- | --- | --- |
| T1 | Pune o poartă Hadamard pe qubitul q0 și apasă Run. Ce probabilitate are starea 0? | răspunde 50% |
| T2 | Adaugă o poartă CNOT, cu controlul pe q0 și ținta pe q1, după poarta Hadamard. Apasă Run. Ce stări apar și cu ce probabilitate? | răspunde: stările 0 și 3, câte 50% |
| T3 | Mută poarta Hadamard de pe q0 pe q1, apoi anulează mutarea. Apasă Run. | circuitul e la fel ca la T2, iar rezultatul e același |
| T4 | Creează un circuit nou cu 3 qubiți, în care q0 și q1 pornesc din \|1⟩. Pune o poartă Toffoli cu controalele pe q0 și q1 și ținta pe q2. Apasă Run. Care stare are probabilitatea cea mai mare? | răspunde: starea 7, cu 100% |
| T5 | Salvează circuitul cu numele `toffoli.json`, golește circuitul, apoi deschide `toffoli.json` și apasă Run. | rezultatul este din nou starea 7 |
| T6 | Mărește textul la „Foarte mare”, activează paleta pentru daltonism, apoi comută rezultatele pe Tabel. Ce probabilitate exactă are starea 7? Apasă Run la final. | răspunde 100% (în tabel apare `100.0000%`) |

Pentru fiecare sarcină, evaluatorul notează:

| Participant | Sarcina | Reușită (da / nu / cu indiciu) | Simularea din log | Timp de construire (s) | Erori | Anulări | Observații (unde a ezitat, ce a încercat întâi) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| | T1 | | | | | | |
| | T2 | | | | | | |
| | T3 | | | | | | |
| | T4 | | | | | | |
| | T5 | | | | | | |
| | T6 | | | | | | |

---

## Partea C — Scala de utilizabilitate a sistemului (SUS)

Încercuiește cât de mult ești de acord cu fiecare afirmație: 1 = deloc de acord, 5 = complet de acord.
Răspunde repede, după prima impresie. Dacă nu știi ce să răspunzi, alege 3.

| Nr. | Afirmația | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- | --- |
| C1 | Cred că mi-ar plăcea să folosesc des această aplicație. | | | | | |
| C2 | Aplicația mi s-a părut inutil de complicată. | | | | | |
| C3 | Aplicația mi s-a părut ușor de folosit. | | | | | |
| C4 | Cred că aș avea nevoie de ajutorul unei persoane pricepute ca să pot folosi aplicația. | | | | | |
| C5 | Funcțiile aplicației mi s-au părut bine integrate. | | | | | |
| C6 | Aplicația mi s-a părut prea inconsecventă. | | | | | |
| C7 | Cred că majoritatea oamenilor ar învăța foarte repede să folosească aplicația. | | | | | |
| C8 | Aplicația mi s-a părut foarte greoaie. | | | | | |
| C9 | M-am simțit foarte sigur pe mine folosind aplicația. | | | | | |
| C10 | A trebuit să învăț multe lucruri înainte să mă pot descurca cu aplicația. | | | | | |

**Calculul scorului (de evaluator):**
pentru afirmațiile cu număr impar (C1, C3, C5, C7, C9) se ia răspunsul minus 1;
pentru cele cu număr par (C2, C4, C6, C8, C10) se ia 5 minus răspunsul.
Suma celor 10 valori se înmulțește cu 2,5 și dă un scor între 0 și 100.
Un scor peste 68 este considerat peste medie.

---

## Partea D — Întrebări despre interfață

1 = deloc de acord, 5 = complet de acord.

| Nr. | Afirmația | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- | --- |
| D1 | Am găsit ușor în paleta de porți poarta de care aveam nevoie. | | | | | |
| D2 | Culorile și formele diferite ale porților m-au ajutat să le deosebesc. | | | | | |
| D3 | Plasarea porților (click sau tragere cu mouse-ul) a mers cum mă așteptam. | | | | | |
| D4 | Când am greșit, mesajul din bara de stare și celula colorată în roșu mi-au arătat clar ce s-a întâmplat. | | | | | |
| D5 | Anulează și Refă au funcționat cum mă așteptam. | | | | | |
| D6 | Histograma și tabelul au arătat clar rezultatele simulării. | | | | | |
| D7 | Am înțeles cum sunt notate stările (în hexazecimal, cu q0 ca bitul cel mai puțin semnificativ). | | | | | |
| D8 | Textul a fost ușor de citit (mărime, contrast). | | | | | |

---

## Partea E — Întrebări deschise

- E1. Ce ți-a plăcut cel mai mult la aplicație?
- E2. Ce ți s-a părut cel mai greu sau te-a încurcat?
- E3. Ce ai schimba prima dată?
- E4. Ai folosi aplicația la un curs de calcul cuantic? De ce?

---

## Centralizarea rezultatelor (pentru raport)

Se completează după toate sesiunile, din fișele de observație, din loguri și din chestionare.

| Participant | Sarcini reușite (din 6) | Timp total de construire (s) | Erori | Anulări | Scor SUS |
| --- | --- | --- | --- | --- | --- |
| P1 | | | | | |
| P2 | | | | | |
| P3 | | | | | |
| P4 | | | | | |
| P5 | | | | | |
| **Media** | | | | | |

Pentru fiecare sarcină merită comparat timpul mediu și numărul mediu de erori: o sarcină cu multe erori sau anulări arată o parte a interfeței greu de înțeles.
Răspunsurile din partea D și observațiile evaluatorului spun de obicei și de ce.
