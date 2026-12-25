# R467 · Podsumowanie dnia 25 grudnia 2026 (dla właściciela)

[Plan](PLAN.md) · koordynator · sesje 58–67, stan decyzji po sesji 68 · nikt z zewnątrz tego nie czytał · wersja po kontroli spójności ([druga księga](../R453/LEDGER-2.md))

Słowniczek: **dryf** to powolna zmiana w czasie stosunku dwóch skal masy (v i Λ), którą STO dopuszcza i którą mierzą zegary atomowe. **Oklo** to naturalny reaktor jądrowy sprzed 1,8 mld lat; jego ślady mówią, jak bardzo ten stosunek mógł się zmienić od tamtej pory. **Swobodny spadek** to pomiar, czy różne materiały spadają jednakowo. **Pole** to hipotetyczny nośnik zmiany; **liniowe** albo **kwadratowe** mówi, jak zmiana zależy od wartości pola.

## Co ustaliliśmy

| Nr | Ustalenie | Dowód |
|---|---|---|
| 1 | **Scenariusz z wierszy N4 i N10 w STO (pole liniowe, zmiana rzędu procenta) jest wykluczony przez znane pomiary.** N4 mówi: żeby takie pole mogło zmienić v/Λ o 2 %, jego oddziaływanie z Ziemią musi się znosić z dokładnością 3 × 10⁻⁸. Tego nie da się zrobić dla Ziemi i Słońca naraz, bo Słońce to wodór i hel, a Ziemia to żelazo i skały. Granice z pomiarów spadku ciał w stronę Słońca byłyby przekroczone około 100 000 razy, przy założeniach samego N4 (pole zmienia się o około jedną masę Plancka) i o ile stała struktury subtelnej i sprzężenia Yukawy są niezmienne, pole działa na odległość co najmniej Ziemia–Słońce i nic go nie ekranuje. Samo zdanie N4 (warunek konieczny) pozostaje prawdziwe; nieprawdziwe są miejsca, które traktują tę cenę jako możliwą do zapłacenia. | E-423, E-425, E-428, E-433 |
| 2 | STO nie ustala, jak skala Λ zmienia się względem masy Plancka. Różne wiersze STO zakładają po cichu różne wartości tej liczby. Zależą od niej trzy nasze wyniki. | E-420 |
| 3 | W wierszu N12 STO traktuje pole kwadratowe jako swobodne. Tymczasem materia Wszechświata nadaje mu dodatkową masę. Przy jednym odczytaniu STO efekt wynosi około 2 % (przy najmniejszym sprzężeniu), przy drugim od 7 do 12 %, a przy silniejszym sprzężeniu od 27 do 42 %. | E-414, E-418, E-421 |
| 4 | Przy najmniejszym dopuszczonym sprzężeniu (i gdy zmienia się tylko v) anihilacja elektronów i pozytonów we wczesnym Wszechświecie obniża pole kwadratowe o około 25 %; przesunięcie przy nukleosyntezie jest wtedy 1,1–1,3 razy większe niż przy rekombinacji. Zdanie STO „to samo przesunięcie” nie jest więc ścisłe. To osłabia zgodność (z 1,2σ do 1,4–1,7σ), ale niczego nie wyklucza. | E-424, E-426 |
| 5 | STO już zawiera granice z Oklo i z metanolu w pliku `docs/bridges.md`. Brakowało ich tylko w głównej tabeli i w obliczeniach. Przygotowana poprawka to uzupełnia. | E-399, E-410, E-415 |
| 6 | Jeśli zmiana była równomierna przez 1,8 mld lat, granica z Oklo jest 47 razy mocniejsza niż z zegarów, ale tylko dla dwóch lekkich kwarków. Wpływu trzeciego (dziwnego) nikt nie umie policzyć, nawet co do znaku. | E-413, E-419 |
| 7 | Jeśli dryf niesie jedno lekkie pole, to swobodny spadek razem z rozszerzaniem Wszechświata ograniczają go niezależnie od szczegółów („sufit”). To znana fizyka z lat 2001–2008. Dzisiejsze zegary nie doszły do sufitu, o ile ciemna energia jest bliska stałej; sufit zakłada też brak ekranowania i ustaloną liczbę z punktu 2. | E-403, E-405, E-407, E-411 |
| 8 | Czułość zegara torowego na tę zmianę nie jest znana co do znaku ani wielkości. W zakresie opublikowanych wartości dogonienie Oklo zajęłoby od roku do 16 lat; przy mniejszej czułości dłużej. | E-398, E-406 |
| 9 | Model kopii (poza STO) może dać powolny dryf, ale nie tłumaczy ciemnej energii (jej wielkość trzeba wpisać ręcznie) i wymaga od grawitacji współczynnika mniejszego niż 10⁻³⁸. | E-388, E-392 |

Do punktu 1: próbowaliśmy też obronić STO jego własnym tekstem. Z jedenastu możliwych „ratunków” dziewięć nie działa, a dwóch nie da się rozstrzygnąć, bo STO nie opisuje ukrytego sektora (w tym produktów rozpadu pola). Bardzo mała zmiana (do około 1 × 10⁻⁵) nie jest przez te pomiary wykluczona; nie pokazaliśmy modelu, który by ją dawał. Pole kwadratowe (N12) nie jest tym wynikiem objęte. To nie jest nowa fizyka: autorzy wzorów, z których korzysta STO, zaznaczyli tę różnicę między Ziemią a Słońcem w przypisie. Gotowego zestawienia takich granic w druku nie znaleźliśmy; liczba 100 000 to nasze własne zestawienie opublikowanych pomiarów.

## Nasze własne błędy, znalezione i poprawione

1. **Napisałem, że STO nie wspomina o Oklo. To była nieprawda**: sprawdziłem trzy pliki zamiast całego repozytorium. STO podaje Oklo w `docs/bridges.md`. Poprawione we wszystkich notatkach i w artykule P186 przed scaleniem.
2. Notatka R474 przeliczyła wynik cudzej pracy (ruch planet, 2022) na „wykluczenie N4 11–13 razy”. To było nieuprawnione; wycofane po recenzji (E-434). Stało w tym podsumowaniu przez około pół godziny.
3. Pierwsze liczby sufitu użyły ładunku Ziemi bez energii wiązania jąder (0,048 zamiast 0,081). Różnica 5 %.
4. Notatka zbiorcza twierdziła, że wykrycie dryfu blisko dzisiejszej granicy „wykluczyłoby proste modele pola”. Za mocno; poprawione.
5. Rachunek okna N12 pominął masę nadawaną polu przez materię (punkt 3 wyżej). Znalazł to recenzent.
6. W gałęzi z poprawkami dla STO były trzy nieścisłe zdania i jedno pole brakujące w rejestrze; poprawione.

Błędy wykryto przy ponownym sprawdzaniu, w większości przez niezależnych recenzentów, zanim cokolwiek trafiło do głównej wersji STO.

## Co czeka na decyzję

Pełna lista z numerami: [LIST-PL](../R447/LIST-PL.md). Najważniejsze (numery jak na liście):

- **Punkt 1 jest zrobiony:** prośba nr 122 jest scalona, testy po scaleniu przechodzą (220).
- **Punkt 9. Dopisać w STO, że scenariusz N4/N10 dla pola liniowego jest wykluczony?** Polecam: tak. To najważniejsza poprawka merytoryczna dnia. Jest gotowa jako osobna prośba ([prośba nr 123](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/pull/123)), razem z punktami 8 i 10; czeka na Twoją decyzję.
- **Punkt 7. Ustalić w STO liczbę z ustalenia 2.** To decyzja o treści teorii. Warianty z konsekwencjami: [WARIANTY-PL](../R482/WARIANTY-PL.md). Na teraz polecam zostawić tę liczbę otwartą i napisać to wprost.
- **Punkty 2 i 3. Publikacja dokumentu i płatność na GitHubie.** Polecam: publikować po decyzji w punkcie 9; najlepiej po odblokowaniu płatności, a jeśli to potrwa, z lokalnego CI.

Gotowe teksty dopisków po recenzji: [R475, recenzja](../R475/review.md). O suficie gotowa jest tylko część A [propozycji R461](../R461/proposal.md); część B nie jest gotowa.

## Czego nie zrobiono

Żaden fizyk tego nie czytał. Strona z pytaniem do fizyka leży w `correspondence/` i nie została wysłana. Prace źródłowe czytano w części, nie w całości. W głównej wersji STO jest prośba nr 122 (scalona za zgodą właściciela); druga prośba czeka.

## Dopisane po sesji 69 (ten sam dzień, wieczór)

- **Do punktu 1.** Znaleźliśmy nowszy pomiar spadku w stronę Słońca (Ross i in. 2026). Wzmacnia wykluczenie: granice są przekroczone od 100 000 do 400 000 razy. Gotowego zestawienia w druku nadal nie znaleźliśmy; to nie dowód, że go nie ma.
- **Do punktu 3.** Liczby pomijały kwark dziwny. Z nim efekt wynosi do około 4 % (zamiast 2 %), od 8 do 14 % (zamiast 7–12 %) i od 30 do 47 % (zamiast 27–42 %).
- **Do punktu 4.** 1,4–1,7σ obowiązuje, gdy 1 % to wartość „zamrożona”, czyli tak, jak liczy STO. Przy innym odczytaniu, dla najcięższych pól, wychodzi 2,0–2,4σ.
- Wszystkie te poprawki są już w prośbie nr 123.

## Dopisane po sesji 70

- **Pole kwadratowe (N12)** to jedyny opisany w STO wariant dużej zmiany, którego pomiary nie wykluczyły. STO zakładało, że takie pole może stanowić 3 % materii. Nowsze dane pozwalają na około 0,85 %, więc musi ono mocniej działać na materię.
- Przy zmianie o 1 % testy spadania i zegarów przechodzi od 11 do 79 % możliwych przypadków (c = 0) albo od 7 do 38 % (c = 2/7). To miara naszej niewiedzy, nie prawdopodobieństwo.
- Najwięcej powie teraz wczesny Wszechświat: ile wtedy powstało helu. Zależnie od tego, którym danym zaufać, zmiana o 1 % jest tam niepożądana albo dozwolona.

## Dopisane po sesji 71

- Policzyliśmy, ile helu i deuteru powstałoby we wczesnym Wszechświecie z polem kwadratowym. Zmiana o 1 % pasuje do pomiarów tylko przy szczególnym doborze danych o jądrach atomów. Zmiana o 0,5 % pasuje znacznie łatwiej.
- Wyroku nie ma, bo fizycy nie wiedzą, czy jądro deuteru wiąże się mocniej czy słabiej, gdy rosną masy kwarków. Publikacje podają przeciwne znaki.
