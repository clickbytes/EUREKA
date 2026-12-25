# R467 · Podsumowanie dnia 25 grudnia 2026 (dla właściciela)

[Plan](PLAN.md) · koordynator · sesje 58–64 · nikt z zewnątrz tego nie czytał

Słowniczek: **dryf** to powolna zmiana w czasie stosunku dwóch skal masy (v i Λ), którą STO dopuszcza i którą mierzą zegary atomowe. **Oklo** to naturalny reaktor jądrowy sprzed 1,8 mld lat; jego ślady mówią, jak bardzo ten stosunek mógł się zmienić od tamtej pory. **Swobodny spadek** to pomiar, czy różne materiały spadają jednakowo.

## Co ustaliliśmy

| Nr | Ustalenie | Dowód |
|---|---|---|
| 1 | STO już zawiera granice z Oklo i z metanolu w pliku `docs/bridges.md`. Brakowało ich tylko w głównej tabeli i w obliczeniach. Przygotowana poprawka to uzupełnia. | E-399, E-410, E-415 |
| 2 | Granica z Oklo jest 47 razy mocniejsza niż z zegarów, ale tylko dla dwóch lekkich kwarków. Wpływu trzeciego (dziwnego) nikt nie umie policzyć, nawet co do znaku. | E-388…E-393, E-413, E-419 |
| 3 | Jeśli dryf niesie jedno lekkie pole, to swobodny spadek razem z rozszerzaniem Wszechświata ograniczają go niezależnie od szczegółów („sufit”). To znana fizyka z lat 2001–2008. Dzisiejsze zegary do tego sufitu jeszcze nie doszły. | E-403, E-405, E-407 |
| 4 | Wysokość sufitu zależy od jednej liczby, której STO nie ustala: jak skala Λ zmienia się względem masy Plancka. | E-403, E-420 |
| 5 | W wierszu N12 STO traktuje pole jako swobodne. Tymczasem sama materia Wszechświata nadaje temu polu dodatkową masę. Przy jednym odczytaniu STO efekt wynosi 2 %, przy drugim kilkanaście procent lub więcej. | E-414, E-418 |
| 6 | Czułość zegara torowego na tę zmianę nie jest znana co do znaku ani wielkości. Dlatego nie da się powiedzieć, czy dogoni Oklo za rok, czy za szesnaście lat. | E-398, E-406 |
| 7 | Model kopii (poza STO) daje ciemną energię i dryf naraz, ale wymaga od grawitacji współczynnika mniejszego niż 10⁻³⁸. Nie znamy powodu tak małej liczby. | E-388…E-392 |

## Nasze własne błędy, znalezione i poprawione

1. **Napisałem, że STO nie wspomina o Oklo. To była nieprawda**: sprawdziłem trzy pliki zamiast całego repozytorium. STO podaje Oklo w `docs/bridges.md`. Poprawione we wszystkich notatkach i w artykule P186 przed scaleniem.
2. Pierwsze liczby sufitu użyły ładunku Ziemi bez energii wiązania jąder (0,048 zamiast 0,081). Różnica 5 %.
3. Notatka zbiorcza twierdziła, że wykrycie dryfu blisko dzisiejszej granicy „wykluczyłoby proste modele pola”. Za mocno. Poprawnie: wymagałoby określonych warunków albo jedno z założeń zawodzi.
4. Rachunek okna N12 pominął masę nadawaną polu przez materię (punkt 5 wyżej). Znalazł to recenzent.
5. W gałęzi z poprawkami dla STO były trzy nieścisłe zdania i jedno pole brakujące w rejestrze. Znalazły to dwie recenzje; poprawione.

Wszystkie te błędy wykryli niezależni recenzenci, zanim cokolwiek trafiło do STO.

## Co czeka na decyzję

Pełna lista: [LIST-PL](../R447/LIST-PL.md). Najważniejsze:

1. **Scalić poprawki do STO (prośba nr 122)?** Polecam: tak. Trzy recenzje, testy przechodzą (220), dokument się buduje.
2. **Opublikować zbudowany dokument STO**, skoro automatyczna publikacja na GitHubie jest zablokowana płatnością? Polecam: najpierw odblokować płatność; wtedy publikacja ruszy sama.
3. **Dopisać do STO zdanie o suficie i ustalić liczbę z punktu 4?** To decyzja o treści teorii. Tekst jest gotowy: [propozycja](../R461/proposal.md).

## Czego nie zrobiono

Żaden fizyk tego nie czytał. Strona z pytaniem do fizyka leży w `correspondence/` i nie została wysłana. Prace źródłowe czytano w części, nie w całości.
