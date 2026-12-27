# Stan STO na jednej stronie

27 grudnia 2026 · po sesji 80 · [raport po angielsku](../FINDINGS/session-80.md) · STO czytane z gałęzi `main`, wersja 7933ea2d

Żaden fizyk tego nie czytał. Wszystkie sprawdzenia robiły programy AI. Ta strona mówi, co wiemy i czego nie wiemy; nie mówi, że STO jest słuszne albo błędne.

## Czym STO jest dziś

STO to sposób uporządkowania znanej fizyki jedną zasadą: obiektywne jest to, co nie zależy od wyboru opisu (współrzędnych, jednostek, zegara, kolejności zapisu, skali). Z tej zasady wynika jedna rzecz do zmierzenia: stosunek dwóch skal mas w przyrodzie, czyli „wartości Higgsa” (od niej zależy masa elektronu i kwarków) do „skali silnej” (od niej zależy większość masy protonu). Jeśli ten stosunek zmienia się w czasie lub miejscu, różne rodzaje materii inaczej odmierzają czas i inaczej spadają.

STO nie podaje, o ile ten stosunek się zmienia. Dlatego brak efektu jej nie obala. Tak pisze samo STO.

## Co jest wykluczone

| Scenariusz | Stan | Skąd to wiemy |
|---|---|---|
| Zmiana o około 1 % przez pole działające „wprost” (liniowo) | wykluczona, o około sto tysięcy razy | Ciała o różnym składzie spadałyby różnie w stronę Słońca. Ogólny wynik jest w druku od lutego 2025. Nasz jest tylko węższy krok: dostrojenie do składu Ziemi nie pomaga, bo zostaje Słońce. |
| Zmiana o 1 % przez pole działające „kwadratowo”, obecna od pierwszych minut | nie pasuje do helu i deuteru przy nowszym pomiarze helu i środkowej wartości z obliczeń deuteru | sesje 71, 72 i 80 |

## Co zostaje otwarte

1. **Mała zmiana, do około 1 %.** Pierwsze minuty Wszechświata (wtedy powstał hel) dopuszczają najwyżej 1 %, a przy części założeń nie dają granicy w zbadanym zakresie.
2. **Hipoteza opcjonalna** („domknięcie globalne”): energia pustej przestrzeni wynika z całej historii materii. Wymaga Wszechświata zamkniętego (skończonego jak powierzchnia kuli), ciemnej energii, która słabnie, i późniejszego zapadnięcia.

## Co nowego dała sesja 80

**Spór o tempo rozszerzania („napięcie Hubble'a”).** Pomiar lokalny daje 73,2, a wyliczenie z promieniowania tła i odległości galaktyk 68,2 (w km/s na megaparsek). Cięższy elektron w młodym Wszechświecie zbliża drugą liczbę do pierwszej. STO ma na to naturalny mechanizm: większą wartość Higgsa.

Wynik: jeśli ta zmiana była obecna już w pierwszych minutach, to podnosi 68,2 najwyżej do 69,9, czyli o 1,7 z brakujących 5. Ten wynik ma trzy warunki: nowszy pomiar helu, środkowa wartość z obliczeń deuteru i różnica mas neutronu i protonu pochodząca od kwarków nie mniejsza niż 1,71 MeV (najniższa z czterech sprawdzonych wartości; przy wartości 2,05 wychodzi tylko 1,1). Przy starszym pomiarze helu albo przy uwzględnieniu błędu obliczeń deuteru zbadany zakres kończy się, zanim pojawi się granica. Całego sporu nie wyjaśnia żaden zbadany przypadek, ale do tego trzeba by zmiany 2,9–4,8 %, a liczono tylko do 1,2 %. To nie jest więc wykluczenie.

Recenzent AI znalazł w pierwszej wersji tego wyniku pięć błędów, a drugi recenzent w samej pracy sześć kolejnych. Zakres „od 5 do 34 %” został wycofany. Poprawiona wersja to [praca P190](../papers/P190/paper.pdf).

**Hipoteza opcjonalna.** Nikt nie opublikował dopasowania takiego Wszechświata, jakiego ona wymaga. W modelach sąsiednich dane lekko wskazują przestrzeń otwartą: w jednym o mniej niż 1 odchylenie, w drugim o około 2. Linię „przeciw” ustawiliśmy z góry na 3. Pełny przegląd galaktyk DESI (pierwsze wyniki o ciemnej energii zapowiedziano na 2027) może ją osiągnąć tylko wtedy, gdy dzisiejsze wskazanie się utrzyma. Pozostałych wymagań (stałość ciemnej energii, przyszłe zapadnięcie) nie da się rozstrzygnąć obserwacją. [Karta](../experiments/R612/CARD.md).

## Liczby z sąsiednich laboratoriów

Na 11 mierzonych wielkości, licząc łagodniej: 5 leży w granicach 1 odchylenia od pomiaru, 3 między 1 a 2, 3 między 2 a 3, żadna dalej. Licząc ostrzej: 4, 3, 1 i 2 dalej niż 3, a jedna jest nierozstrzygnięta. To są dane wejściowe z innych laboratoriów, nie wyniki EUREKI.

## Co mogłoby sprawić, że STO coś przewidzi

- Ustalenie przez autora, do czego pole się sprzęga (liczba c w STO jest zostawiona otwarta).
- Dopasowanie do danych Wszechświata z hipotezy opcjonalnej. Wymaga programu, którego w EUREKA nie uruchamiamy.

## Decyzje właściciela z 27 grudnia 2026

- Prośba 127 w STO została scalona. Jej podstawa była w tej sesji wyprowadzona drugi raz i się zgadza.
- Trzy poprawki tekstu STO zostały scalone (prośba 128): błąd przepisania liczby w `docs/decision-o5.md`, uczciwe przypisanie autorstwa przy wierszu N4 i notka przy wierszu N12 o tym, ile taka zmiana może dać w sporze o tempo rozszerzania. Osobny recenzent AI znalazł w pierwszej wersji tych poprawek sześć usterek; naprawiono je przed scaleniem.
- Fizykowi na razie niczego nie pokazujemy. Na początku pliku [README](../README.md) jest stałe zaproszenie dla fizyka: jedna praca do przeczytania (P190), jej znana luka i sposób odpowiedzi. Nic nie zostało wysłane.
- Stare kopie robocze STO zostały usunięte (39 GB). Wszystkie gałęzie zostały na GitHubie.

## Co dalej

Powtórzyć obliczenie pierwszych minut dla zmian do 5 %. Potem praca P190 dostanie jasny wniosek i pytanie o czytelnika z zewnątrz wraca do właściciela. Każde kolejne scalenie do głównej gałęzi STO nadal wymaga osobnego „tak”.
