# Decyzje w sprawie STO, po polsku

2026-12-24, zmienione 2026-12-25. To krótsza wersja [pełnej listy](LIST.md) dla autora STO (Szczególnej Teorii Obiektywności). Jeśli coś się nie zgadza, ważniejsza jest pełna lista. **Aktualizacja z 2026-12-25:** na prośbę autora odpowiedzi wybrał koordynator AI: „1 tak, 2 tak, 3 dodatek, 4 tak, 5 jak polecasz, 6 tak”. Poprawki są na osobnej gałęzi STO (commit `0d916c3`), nie w wersji głównej. Każdą można cofnąć. Zobacz [decyzję 12](../../docs/roadmaps/DECISIONS.md).

**Jak odpowiedzieć:** wystarczy na przykład „1 tak, 2 tak, 3 dodatek, 4 tak, 5 jak polecasz, 6 tak”. To przykład z samymi polecanymi odpowiedziami; inne są równie dobre. Można też odrzucić pojedynczy punkt, na przykład „5 jak polecasz oprócz C9”. Gdzie nie odpowiesz, w STO nic się nie zmieni. [Co będzie dalej, krok po kroku](../R422/PLAN-PL.md).

**Dryf** to bardzo powolna zmiana czegoś, co zwykle uważa się za stałe.

## 1. Błędy

Jedno „tak” przyjmuje wszystkie 12 poprawek. Wierszy jest mniej, bo jeden obejmuje pięć poprawek naraz.

| Co jest nie tak | Co proponujemy (jeszcze niewprowadzone w STO) |
|---|---|
| STO pisze, że pewnych zmian w ogóle nie da się zobaczyć. Ruch Księżyca mierzony zegarem atomowym mógłby jedną z nich pokazać. (A1) | Zdanie mówi tylko o przypadkach, w których jest prawdziwe. |
| Reguła o zegarach mówi o każdym zegarze. Nie działa jednak dla zegara, którym jest ruch po orbicie. (A3) | Reguła mówi o zegarach z materii, na przykład atomowych. |
| STO pisze, że duży dryf zegarów obaliłby teorię. Taki wynik pokazałby właśnie to, co teoria opisuje. (A4) | Wycofać to zdanie. |
| STO podaje największe tempo dryfu, na jakie pozwalają pomiary: 8,4 × 10⁻¹⁷ na rok. To za mało. (A5) | 1,04 × 10⁻¹⁶ na rok, czyli o około jedną czwartą więcej. |
| Kilka innych liczb zależy od tej jednej. (A6, A7, A8, A24, A25) | Przeliczyć je, także w programach i testach. Po przeliczeniu jedna wcześniejsza prognoza STO minimalnie nie zgadza się z nową liczbą, i to tylko w jednym wariancie. |
| STO podaje pomiar, którego nie da się wykonać: że przestrzeń jest dokładnie płaska. (A21) | Napisać, że pomiar może wykazać tylko jedno: że przestrzeń jest otwarta. Gdyby tak wyszło, ta część STO upada. Dotąd tego nie wykazano. |
| STO pisze, że zegar oparty na jądrze toru jest około 10 000 razy czulszy od atomowego, i podaje, po ilu latach coś zmierzy. Dane, z których wzięto tę liczbę, zostały później poprawione. (A26, dodane 2026-12-25) | Napisać, że ten zegar będzie prawdopodobnie dużo czulszy, ale dziś nikt pewnie nie wie, o ile. Czas oczekiwania podać tylko warunkowo, dla starej liczby. |
| Notatka mówi, że dzisiejsze dane o ciemnej energii sprawdzają teorię. Tak nie jest, bo zapowiadana zmiana może nastąpić później. (A23) | Poprawić to zdanie. |

**Polecam: tak.**

## 2. Dlaczego przestrzeń miałaby być zamknięta (A20)

STO twierdzi, że przestrzeń jest zamknięta, także w przypadkach, dla których tego nie udowodniło. Proponujemy dodać krótkie uzasadnienie. Sprawdziliśmy je sami, ale programy STO go nie sprawdzają.

**Polecam: tak.**

## 3. Zasada o energii pustej przestrzeni

Według tej zasady energię pustej przestrzeni ustala cała historia materii we wszechświecie. Jak ważna ma być w STO?

| Odpowiedź | Zysk | Cena |
|---|---|---|
| **rdzeń** | STO mówi, skąd bierze się energia pustej przestrzeni | wszechświat musi być zamknięty, mieć początek i kiedyś się zapaść. Jeśli przestrzeń okaże się otwarta albo przyspieszanie nigdy się nie skończy, upada całe STO w tej postaci, a nie tylko dodatek |
| **dodatek** | kształt przestrzeni nie może obalić całego STO | STO bez tego dodatku nie wyjaśnia tej energii |
| **zostaw otwarte** | nie trzeba dziś wybierać | czytelnik nie wie, co STO naprawdę twierdzi |

**Polecam: dodatek.** To Twoja decyzja, bo dzisiejsze dane jej nie rozstrzygają. Notatka w repozytorium STO zawiera zalecenie AI, by wybrać „rdzeń”. Jest tam oznaczone jako nie Twoje.

## 4. Niejasne miejsca

Trzynaście miejsc można źle zrozumieć, bo brakuje w nich założenia albo brzmią zbyt pewnie. (A2, A9 do A19, A22) Bez poprawek to ryzyko zostaje.

**Polecam: tak dla wszystkich.**

## 5. Pytania, przy których każda odpowiedź jest dopuszczalna

„Jak polecasz” przyjmuje całą kolumnę „Polecam”. Odmowa przy danym punkcie zostawia obecny tekst. Przy C6, C7, C8 i C10 pełna lista nie zawiera zalecenia, więc to dodatkowe sugestie.

| Nr | Pytanie | Polecam |
|---|---|---|
| C1 | Jak STO ma się przedstawiać? | „Sposób uporządkowania znanej fizyki plus jedna hipoteza, którą można pominąć”. Brzmi skromniej niż „teoria”. |
| C2 | Skąd biorą się masy i rozmiary? | Z mas wpisanych w równania i z tego, jak siły zmieniają się z energią. |
| C3 | W STO siła elektryczności jest stała, choć zasada STO każe unikać rzeczy ustalonych z góry. Napisać o tym? | Tak, jako o sprawie otwartej. |
| C4 | Czy materia, która wpadła do czarnej dziury, nadal wlicza się do historii z punktu 3? | Napisać: „nie rozstrzygnięto”. |
| C6 | Dodać do tabeli trzy ograniczenia: z odległej galaktyki, z naturalnego reaktora w Oklo i z ilości helu po Wielkim Wybuchu? | Tak, razem z założeniami. Wyniki z Oklo i z helu zależą od modeli jąder, a wynik z helu policzyliśmy sami w EUREKA. |
| C7 | STO stawia polu Higgsa dwa warunki przy najwyższej energii. Czy oba mają działać dokładnie, oba w przybliżeniu, czy tylko pierwszy? | Oba w przybliżeniu. Gdyby oba miały działać dokładnie, nie zgadzałoby się to z danymi, chyba że istnieją nieznane cząstki. „Oba w przybliżeniu” i „tylko pierwszy” pasują do danych podobnie, choć nie idealnie. |
| C8 | Dodać granicę wspólnej zmiany wszystkich mas, wynikającą z ruchu Księżyca? | Tak, z założeniami. To znany wynik zapisany innymi słowami; zmiany nie wykryto. |
| C9 | Dodać nowe założenie, które dane mogłyby obalić? | Nie. |
| C10 | Napisać, jaki wynik świadczyłby przeciw modelowi mas w STO? | Tak. Dziś STO nie podaje takiego wyniku. Do sprawdzenia trzeba jednak najpierw coś wykryć: dryf zegarów albo różnicę w spadaniu ciał. Dotąd się to nie udało. |
| C11 | Podać znane teorie jako przykład tego modelu? | Tak, ale tylko jako przykład. W tych teoriach siła elektryczności też minimalnie się zmienia. W jednej z nich dryf widoczny dla dzisiejszych zegarów wymagałby sztucznego dopasowania liczb. |

## 6. Dwie propozycje do zatwierdzenia

Wcześniej pytaliśmy, co autor miał na myśli. Teraz nie trzeba już tego pamiętać. Jedno „tak” przyjmuje obie propozycje. Odmowa zostawia obecny tekst.

- **C5, liczby N10 i N4.** Mówią, jak dokładnie musiałyby się znieść pewne siły, żeby dryf nie psuł zwykłego spadania ciał. W N10 pomieszano dwie jednostki, więc zamiast 4 × 10⁻⁸ powinno być około 2 × 10⁻⁸. W N4 opis i liczby do siebie nie pasują, a zapis nie rozstrzyga, co było zamierzone. Proponujemy zostawić opis i poprawić liczby. Liczby zmniejszają się od około 1,4 do 2 razy.
- **Q1, wszechświat, który najpierw się kurczy, a potem rośnie.** Zasada z punktu 3 może wtedy znaczyć dwie różne rzeczy: że średnie zakrzywienie czasoprzestrzeni wynosi zero albo że energię pustej przestrzeni daje pewien wzór (Λ). Proponujemy wzór. Zakładamy przy tym między innymi, że przejście od kurczenia do rośnięcia powoduje sama grawitacja. Tego nie udowodniono i proponowany tekst to mówi. Nie ma też jeszcze pełnego przykładu takiego wszechświata, w którym zasada w ogóle działa.

**Polecam: tak.**
