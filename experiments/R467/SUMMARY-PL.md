# R467 · Podsumowanie dnia 25 grudnia 2026 (dla właściciela)

[Plan](PLAN.md) · koordynator · sesje 58–67 · nikt z zewnątrz tego nie czytał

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

## Dopisane po sesji 65 (najważniejsze ustalenie dnia)

| Nr | Ustalenie | Dowód |
|---|---|---|
| 8 | **Scenariusz z wiersza N4 w STO jest wykluczony przez znane pomiary.** N4 mówi: żeby pole liniowe mogło zmienić v/Λ o 2 %, jego sprzężenie z Ziemią musi się znosić z dokładnością 3 × 10⁻⁸. Tego nie da się zrobić dla Ziemi i Słońca naraz, bo Słońce to wodór i hel, a Ziemia to żelazo i skały. Pomiary spadku ciał w stronę Słońca (waga skręceń, laserowe pomiary odległości Księżyca) byłyby przekroczone około 100 000 razy. Dotyczy to pola liniowego, bez ekranowania; nie dotyczy pola kwadratowego (N12). Recenzent próbował to obalić i nie zdołał; pewność wysoka. To nie nowa fizyka: autorzy wzorów, z których korzysta STO, sami to zaznaczyli w przypisie. | E-423, E-425 |
| 9 | Anihilacja elektronów i pozytonów we wczesnym Wszechświecie obniża wartość pola kwadratowego o około 25 %. Zdanie STO „to samo przesunięcie przy nukleosyntezie co przy rekombinacji” nie jest więc ścisłe: przy nukleosyntezie przesunięcie jest 1,1–1,3 razy większe. To osłabia zgodność (z 1,2σ do 1,4–1,7σ), ale niczego nie wyklucza. | E-424, E-426 |

Po sesji 66: próbowaliśmy też obronić STO jego własnym tekstem (jedenaście możliwych „ratunków”) i żaden nie działa (E-428). Uwaga: przez krótki czas twierdziliśmy, że wyklucza go też opublikowana analiza ruchu planet z 2022 r. Recenzja pokazała, że to przeliczenie było nieuprawnione, i zdanie wycofaliśmy (E-434). Wniosek opiera się więc na naszym własnym zestawieniu opublikowanych pomiarów; w druku takiego zestawienia nie znaleźliśmy. Wykluczona jest zmiana rzędu procenta; bardzo mała zmiana (do około 2 × 10⁻⁵) pozostaje możliwa.

Konsekwencja punktu 8: zdania STO, które traktują tę cenę jako możliwą do zapłacenia (`docs/theory.md`, wiersz N10 i wiersz tabeli „allowed for lifetimes…”), wymagają dopisku. To zmiana treści teorii, więc decyzja należy do właściciela; gotowe teksty dopisków są w [R475](../R475/proposal.md).

## Nasze własne błędy, znalezione i poprawione

1. **Napisałem, że STO nie wspomina o Oklo. To była nieprawda**: sprawdziłem trzy pliki zamiast całego repozytorium. STO podaje Oklo w `docs/bridges.md`. Poprawione we wszystkich notatkach i w artykule P186 przed scaleniem.
2. Pierwsze liczby sufitu użyły ładunku Ziemi bez energii wiązania jąder (0,048 zamiast 0,081). Różnica 5 %.
3. Notatka zbiorcza twierdziła, że wykrycie dryfu blisko dzisiejszej granicy „wykluczyłoby proste modele pola”. Za mocno. Poprawnie: wymagałoby określonych warunków albo jedno z założeń zawodzi.
4. Rachunek okna N12 pominął masę nadawaną polu przez materię (punkt 5 wyżej). Znalazł to recenzent.
5. Notatka R474 przeliczyła wynik cudzej pracy (ruch planet, 2022) na „wykluczenie N4 11–13 razy”. To było błędne; wycofane po recenzji.
6. W gałęzi z poprawkami dla STO były trzy nieścisłe zdania i jedno pole brakujące w rejestrze. Znalazły to dwie recenzje; poprawione.

Wszystkie te błędy wykryli niezależni recenzenci, zanim cokolwiek trafiło do STO.

## Co czeka na decyzję

Pełna lista: [LIST-PL](../R447/LIST-PL.md). Najważniejsze:

1. **Scalić poprawki do STO (prośba nr 122)?** Polecam: tak. Trzy recenzje, testy przechodzą (220), dokument się buduje.
2. **Opublikować zbudowany dokument STO**, skoro automatyczna publikacja na GitHubie jest zablokowana płatnością? Polecam: najpierw odblokować płatność; wtedy publikacja ruszy sama.
3. **Dopisać w STO, że scenariusz N4/N10 dla pola liniowego jest wykluczony przez spadek w stronę Słońca?** Polecam: tak, to najważniejsza poprawka merytoryczna dnia. Przygotujemy ją jako osobną prośbę, nie w nr 122.
4. **Dopisać do STO zdanie o suficie i ustalić liczbę z punktu 4?** To decyzja o treści teorii. Tekst jest gotowy: [propozycja](../R461/proposal.md).

## Czego nie zrobiono

Żaden fizyk tego nie czytał. Strona z pytaniem do fizyka leży w `correspondence/` i nie została wysłana. Prace źródłowe czytano w części, nie w całości.
