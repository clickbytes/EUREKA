# Lista dla właściciela (sesje 58–68)

2026-12-25. Każdy punkt ma naszą rekomendację. Nic z tej listy nie zostało zrobione bez Twojej zgody. **Aktualny stan punktów jest na końcu, w części „Stan po sesji 68”.**

| Nr | Decyzja | Co się zmieni | Rekomendacja | Gdzie |
|---|---|---|---|---|
| 1 | Scalić poprawkę STO-CORR-02 do głównej wersji STO | Główna tabela STO wymieni dwie granice, które STO ma już w innym pliku (metanol i reaktor Oklo). Cztery przestarzałe liczby w planie dostaną datowane dopiski. Żadna granica się nie zmienia. | **Tak.** To uzupełnienie i sprzątanie po poprawce z rana. Testy przechodzą (220), dokument się buduje. Gałąź przeszła też niezależną recenzję (R451); trzy usterki poprawiono. | [prośba o scalenie nr 122 w STO](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/pull/122) · [audyt R444](../R444/NOTES.md) |
| 2 | Opublikować zbudowany dokument STO w wydaniu „document-latest” | Publiczne pliki PDF i HTML przestaną pokazywać wersję z 16 grudnia. | **Tak**, po punkcie 1; najlepiej po odblokowaniu płatności, a jeśli to potrwa, z lokalnego CI. | lokalne CI, [opis](https://github.com/clickbytes/RESEARCH-INFRA/blob/main/docs/WORKSTATION-CI.md) |
| 3 | Odblokować płatności na GitHubie | Wróci automatyczne sprawdzanie i publiczna strona STO. | Tylko Ty możesz to zrobić. Lokalne CI działa w zastępstwie. | — |
| 4 | Propozycje nr 11 i 15 w STO | Obie wymagają zmian, które mamy rozpisane. | Bez pośpiechu. Na „tak” naniesiemy zmiany na ich gałęziach. | [R430](../R430/NOTES.md) |
| 5 | Pytanie do fizyka | Strona jest wstrzymana i poprawiona. | **Nie wysyłać w tej formie.** Model, którego dotyczy, okazał się ćwiczeniem, nie przewidywaniem. | [korespondencja](../../correspondence/README.md) |

## Co ustaliliśmy, prostymi słowami

- **Model z kopiami** (spoza STO) działa na papierze, ale bez precyzyjnego dostrojenia daje zmianę stałych co najmniej 25 razy mniejszą, niż widzą dzisiejsze zegary. Nie tłumaczy też własnego, bardzo małego sprzężenia.
- **Reaktor Oklo.** Naturalny reaktor jądrowy sprzed 1,8 miliarda lat ogranicza powolną zmianę badaną w STO około 47 razy mocniej niż zegary atomowe, jeśli zmiana była równomierna przez cały ten czas. Ta granica ma jednak dużą niepewność, bo nikt nie umie policzyć wkładu kwarka dziwnego.
- **Zegar torowy.** Jest jedynym znanym przyrządem, który mógłby zejść poniżej Oklo. Jego czułość na tę zmianę nie jest ustalona: nie wiadomo nawet, jaki ma znak. Przy typowej wartości z literatury potrzeba około 12 lat pomiarów; w całym zakresie opublikowanych wartości od roku do 16 lat.
- **STO.** W sprawie Oklo STO nie zawierało fałszywego zdania: granica już w nim była, poza główną tabelą. Później znaleźliśmy w STO inne zdania, które wymagają poprawki (punkty 9 i 10).

## Dopisane po sesji 61

| Nr | Decyzja | Co się zmieni | Rekomendacja | Gdzie |
|---|---|---|---|---|
| 6 | Dopisać do STO jedno zdanie o „suficie” dryfu | STO powie wprost, że swobodny spadek razem z rozszerzaniem Wszechświata ogranicza dryf niesiony przez jedno lekkie pole, z odwołaniem do pracy z 2008 r. To znana fizyka. | **Tak, ale bez pośpiechu.** To uzupełnienie, nie poprawka. Tekst przygotujemy na „tak”. | [R452](../R452/NOTES.md) |

- **Sufit.** Jeśli zmianę niesie jedno lekkie pole, to dwa znane pomiary razem (swobodny spadek i tempo rozszerzania Wszechświata) ograniczają ją niezależnie od szczegółów. Dzisiejsze zegary nie doszły do tej granicy, o ile ciemna energia jest bliska stałej. To znany wynik z lat 2001–2008, nie nasze odkrycie.

## Dopisane po sesji 62

Prośba nr 122 w STO zawiera teraz także obliczenie dwóch wierszy (metanol i Oklo) z testami. Kolejne tematy z uzasadnieniem są w [R457](../R457/NOTES-PL.md).

## Dopisane po sesji 63

- Prośba nr 122 w STO przeszła drugą, wrogą recenzję (R460): żadna liczba nie była błędna, dwie drobne usterki poprawiono. Rekomendacja recenzenta i moja: scalić.
- Zdanie o „suficie” (punkt 6) jest gotowe jako tekst: [propozycja](../R461/proposal.md), część A.
- Kwark dziwny (R458): jego udział w masie protonu jest znany i dodatni; granica z zegarów to wtedy 1,09–1,11 × 10⁻¹⁶ na rok zamiast 1,04. Natomiast jego wpływu na wynik z Oklo nikt nie umie policzyć, nawet co do znaku.

## Dopisane po sesji 64

| Nr | Decyzja | Co się zmieni | Rekomendacja | Gdzie |
|---|---|---|---|---|
| 7 | Ustalić w STO, jak skala Λ zmienia się względem masy Plancka | Dziś różne wiersze STO zakładają po cichu różne wartości tej liczby (0 w jednym, −0,093 w innym; dla Ziemi właściwa wartość kompensacji to −0,081). Od niej zależy „sufit” i okno N12. | **Tak: to decyzja o treści teorii, którą może podjąć tylko właściciel.** Przygotujemy warianty z konsekwencjami. | [R465](../R465/NOTES.md) |
| 8 | Dopisać w N12, że pole traktuje się jako swobodne | Czytelnik dowie się, że pominięto masę, którą polu nadaje materia, i kiedy to wolno. | **Tak.** Jedno zdanie, gotowe. | [R463](../R463/NOTES.md) |

Podsumowanie całego dnia po polsku: [R467](../R467/SUMMARY-PL.md).

## Dopisane po sesji 65

| Nr | Decyzja | Co się zmieni | Rekomendacja | Gdzie |
|---|---|---|---|---|
| 9 | Dopisać w STO, że scenariusz N4/N10 (pole liniowe) jest wykluczony przez spadek ciał w stronę Słońca | STO przestanie przedstawiać ten scenariusz jako możliwy za cenę dostrojenia. Nie dotyczy to pola kwadratowego (N12), dla którego swobodny spadek odrzuca część przypadków, więc też nie jest ono potwierdzone. | **Tak.** Najważniejsza poprawka merytoryczna dnia; sprawdzona wrogą recenzją. Jako osobna prośba, po Twoim „tak”. | [R468](../R468/NOTES.md), [R470](../R470/review.md) |
| 10 | Poprawić w N12 zdanie o nukleosyntezie | Przy najmniejszym sprzężeniu przesunięcie przy nukleosyntezie jest 1,1–1,3 razy większe niż przy rekombinacji (przy silniejszym więcej); zgodność słabnie z 1,2σ do 1,4–1,7σ. | **Tak**, razem z punktem 8. | [R469](../R469/NOTES.md) |

Po sesji 66: teksty dopisków do punktów 7–10 są w [R475](../R475/proposal.md); wersje poprawione po recenzji w [recenzji R475](../R475/review.md). Nic nie zostało zmienione w STO.

## Stan po sesji 68

| Nr | Stan | Co zostało |
|---|---|---|
| 1 | **Zrobione.** Prośba nr 122 jest w głównej wersji STO od 25 grudnia (2fd8b9e). Testy po scaleniu przechodzą (220). | nic |
| 7 | Warianty liczby c opisane po polsku: [WARIANTY-PL](../R482/WARIANTY-PL.md). | **Twój wybór.** Zalecenie: na teraz „zostaw otwarte”. |
| 8, 9, 10 | Przygotowane jako druga, osobna prośba w STO ([prośba nr 123](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/pull/123)). **Nie scalona.** | **Twoje „tak” lub „nie”.** Zalecenie: tak. |
| 2, 3 | Bez zmian: publiczna strona pokazuje wersję z 16 grudnia, płatność zablokowana. | odblokować płatność |
| 4, 6 | Bez zmian. | bez pośpiechu |
| 5 | Nic nie wysłano. Pytania na kiedyś: [lista po polsku](../../correspondence/PYTANIA-NA-POZNIEJ.md). | nic teraz |

Po sesji 69: prośba nr 123 ma już nowszy pomiar z 2026 roku i poprawione liczby dla N12. Ostatnia recenzja: brak zastrzeżeń, zalecenie „scalić” ([R489](../R489/review.md)).

## Stan po sesji 70

| Sprawa | Stan | Co zostało |
|---|---|---|
| Prośba nr 123 (punkty 8, 9, 10) | **Scalona** 25 grudnia za Twoją zgodą. | nic |
| Pole kwadratowe, N12 | Policzone wszystkie testy naraz. **Nie jest wykluczone, ale jest pod presją.** Wynik, poprawiony wykres i strona „co obaliłoby STO” czekają jako [prośba nr 124](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/pull/124). | **Twoje „tak” lub „nie”.** |
| Propozycje nr 11 i 15 (punkt 4) | Poprawione i po recenzji, testy przechodzą. | **Twoje „tak” lub „nie”.** Nr 15 to notatka badawcza; nr 11 to propozycja wyboru, niczego nie przyjmuje. |
| Liczba c (punkt 7) | Bez zmian. | Twój wybór; na teraz polecam „zostaw otwarte”. |
| Publikacja (punkty 2, 3) | Dokument buduje się lokalnie. Strona publiczna jest z 16 grudnia. | Twoja decyzja. |

Później tego dnia: prośby nr 124, 15 i 11 **scalone** za Twoją zgodą. Co dalej, na grafie: [STO-FLOW-PL](../../docs/STO-FLOW-PL.md).

## Stan po sesji 71

| Sprawa | Stan | Co zostało |
|---|---|---|
| Hel i deuter z polem kwadratowym | Policzone i sprawdzone drugim programem. Zmiana o 1 % **słabo pasuje do pomiarów, ale nie jest wykluczona**. Wpis czeka jako [prośba nr 125](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/pull/125). | **Twoje „tak” lub „nie”.** |
| Liczba c (punkt 7) | Hel nie rozstrzyga między c = 0 a c = 2/7. | Twój wybór; można też zostawić otwarte. |
| Publikacja (punkty 2, 3) | Bez zmian: strona publiczna jest z 16 grudnia. | Twoja decyzja. |

## Stan 25 grudnia, po publikacji

Prośby nr 125 i 126 **scalone**. Liczba c **zostaje otwarta**, wpisane do STO. Nowy dokument i strona publiczna są **opublikowane** z wersji 7933ea2. Strona jest teraz brana z gałęzi `gh-pages`; po odblokowaniu płatności trzeba w ustawieniach stron przywrócić źródło „GitHub Actions”. Co dalej: [następna godzina](../../docs/NEXT-HOUR-PL.md).

## Stan po sesji 72

| Sprawa | Stan | Co zostało |
|---|---|---|
| Nowe obliczenie deuteru | Przy jego środkowych wartościach zmiana o 1 % **nie pasuje** (przy ustalonej gęstości materii). Zależy od ekstrapolacji. | Wpis do STO: **Twoje „tak” lub „nie”.** |
| Praca z 2024 o reakcji odwrotnej | Jej wykresy odtwarzają się tylko przy niezmienionej reakcji odwrotnej. Wniosek z wykresów, kodu autorów nie widzieliśmy. | Czy napisać do autorów: **Twoja decyzja**; nic nie wysłano. |

Wpis o nowym obliczeniu czeka jako [prośba nr 127](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/pull/127) (niescalona).
