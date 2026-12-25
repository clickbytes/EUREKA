# Co dokładnie trzeba zrobić, po kolei

2026-12-25. **Aktualizacja, ten sam dzień:** kroki aż do gałęzi STO i poprawionego P186 są zrobione ([sesja 56](../../FINDINGS/session-56.md)). Listu nie wysyłamy. Poprawki są też już w głównej wersji STO ([sesja 57](../../FINDINGS/session-57.md)). Tabela niżej pokazuje stan sprzed zmian.

| Krok | Co | Kto | Stan |
|---|---|---|---|
| 1 | Odpowiedzieć na [listę decyzji](../R347/LIST-PL.md) | Ty | czeka |
| 2a | Nałożyć jedną łatkę na nową gałąź STO: [dodatek](all-local.patch), [rdzeń](all-global.patch) albo [otwarte](all-open.patch) | AI | łatki gotowe i przetestowane |
| 2b | Narysować od nowa wykresy, wpisać decyzję do `docs/progress.json`, dodać wpis do `FINDINGS.md` w STO | AI | po 2a |
| 2c | Pełne testy na GitHubie, przegląd zmian, potem scalenie do `main`. Scalenie odświeża publiczną stronę STO | AI, scalenie za Twoją zgodą | po 2b |
| 3a | Poprawić P186, bo około dziesięciu miejsc będzie nieaktualnych | AI | po 2c |
| 3b | Wybrać fizyka i wysłać P186 z [listem 3](letter-3.md) | Ty | po 3a |
| 4 | Zegar o skończonych rozmiarach | AI | [zrobione](../R421/NOTES.md) |

## Najważniejsza decyzja: punkt 3 listy

Polecam „dodatek”. „Rdzeń” wymaga, żeby wszechświat miał początek i koniec, a otwarta przestrzeń obaliłaby wtedy całe STO w tej postaci. „Dodatek” kosztuje tyle, że STO bez niego nie wyjaśnia energii pustej przestrzeni.

## Nowa decyzja po kroku 4

STO pisze: „gdzie T = 0, jest porządek, ale nie ma czasu trwania niesionego przez materię”. T to wielkość, która mówi, jak bardzo materia ma własną skalę. Znaleźliśmy przykład na papierze, w którym wewnątrz urządzenia T = 0, a wahadło mimo to tyka. Całe T siedzi w ściance.

- **Zawęzić zdanie** do całego, odizolowanego urządzenia. Polecam: wtedy zgadza się z udowodnionym twierdzeniem E6.
- **Zostawić** i napisać wprost, że to definicja czasu trwania.

Tego nie ma w żadnej łatce, bo to zmiana postulatu O2.
