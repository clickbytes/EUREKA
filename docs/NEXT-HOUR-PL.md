# Następna godzina: czy deuter wyda wyrok?

2026-12-25 · plan, jeszcze bez wyników · plany R502 do R508 zapisane przed obliczeniami

**Pytanie, na które fizyka chyba jeszcze nie odpowiedziała:** o ile mogła różnić się skala mas cząstek (v) w pierwszych minutach Wszechświata, jeśli użyć najnowszego obliczenia deuteru z listopada 2026 (arXiv:2611.07864)?

**Dlaczego teraz.** Hel nie dał wyroku, bo nie było wiadomo, czy deuter wiąże się mocniej, czy słabiej, gdy rosną masy kwarków. Nowa praca podaje odpowiedź: słabiej. Nie znaleźliśmy nikogo, kto by już przeliczył ją na hel, ale szukaliśmy krótko.

```mermaid
flowchart TD
    A["Start: nowe obliczenie deuteru, listopad 2026"] --> B["0 do 10 min: przeliczyć je na naszą liczbę"]
    A --> S["0 do 15 min: czy ktoś już to zrobił?"]
    A --> E["0 do 25 min: czy praca z 2024 ma błąd w reakcji odwrotnej?"]
    B --> Z{"Czy znak jest pewny?"}
    Z -->|"nie"| X["Zapisać: wyroku nadal nie ma"]
    Z -->|"tak"| C["10 do 35 min: hel i deuter w dwóch programach"]
    C --> D{"Czy zmiana o 1 % pasuje?"}
    D -->|"nie"| D1["1 % odpada; zostaje mniejsza zmiana i nowa granica"]
    D -->|"tak"| D2["Pole kwadratowe przeżywa; podać okno"]
    S --> R["35 do 50 min: wroga recenzja"]
    E --> R
    D1 --> R
    D2 --> R
    X --> R
    R --> W["50 do 60 min: zapis w EUREKA i propozycja do STO"]
    W --> T["Twoja decyzja: scalić do STO"]
    classDef start fill:#cfe8cf,stroke:#373,color:#000
    classDef praca fill:#fbeeb8,stroke:#a80,color:#000
    classDef wynik fill:#e6e6e6,stroke:#777,color:#000
    classDef ty fill:#cfe0f8,stroke:#36a,color:#000
    class A start
    class B,S,E,C,R,Z,D praca
    class X,D1,D2,W wynik
    class T ty
```

## Co już wiemy przed startem

- Z tabeli nowej pracy wychodzi reakcja deuteru około −1,7 ± 0,3 albo −0,8 ± 0,6, zależnie od metody. Obie są ujemne. To szybkie przeliczenie, jeszcze bez recenzji.
- W sesji 71 zmiana o 1 % przy c = 0 pasowała do najnowszego helu tylko dla wartości od +0,4 do +1,3. Spodziewamy się więc, że 1 % odpadnie albo prawie odpadnie. Dla c = 2/7 okno zaczyna się przy −0,2, więc tam jest mniej jasno.
- Druga gałąź: autorzy jednej pracy poprawili w 2025 błąd w reakcji odwrotnej. W pracy z 2024 (arXiv:2402.08626) liczby pasują do tego samego błędu, a poprawki nie znaleźliśmy. To podejrzenie, nie zarzut.

## Co może pójść źle

- Nowe obliczenie deuteru zrobiono przy jednej gęstości siatki i dla cięższych pionów, a wynik przedłużono do prawdziwej masy. Autorzy sami to zaznaczają.
- Ktoś mógł zrobić to samo w ostatnich tygodniach. Wtedy zapiszemy, że to powtórzenie.

**Wynik (26 grudnia):** godzina wykonana, [sesja 72](../FINDINGS/session-72.md). Nowa liczba: deuter wiąże się słabiej; 1 % nie pasuje przy wartościach środkowych; wykresy pracy z 2024 odtwarzają się tylko z niezmienioną reakcją odwrotną.
