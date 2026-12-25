# STO: co wiemy i co dalej

2026-12-25 · stan po publikacji (STO `main` 7933ea2) · [plan na następną godzinę](NEXT-HOUR-PL.md) · żaden fizyk tego nie czytał

Kolory: zielony = zrobione, czerwony = wykluczone, żółty = otwarte, niebieski = Twoja decyzja, szary = jeszcze nie zaczęte.

## 1. Co zostało z teorii

STO dopuszcza, że stosunek dwóch skal masy (v i Λ) zmienił się od wczesnego Wszechświata o około 1 %. Graf pokazuje, które drogi do takiej zmiany jeszcze żyją.

```mermaid
flowchart TD
    A["Czy v/Λ mogło zmienić się o 1 %?"] --> B["Pole liniowe"]
    A --> C["Pole kwadratowe (N12)"]
    A --> D["Brak zmiany"]
    B --> B1["Wykluczone: zdradza je Słońce"]
    B --> B2["Luka: ukryty sektor, nieopisany w STO"]
    C --> C1["Zegary i spadanie: przechodzi część przypadków"]
    C1 --> C2["Hel i deuter z wczesnego Wszechświata"]
    C2 --> C3["c = 0: 1 % słabo pasuje, nie jest wykluczone"]
    C2 --> C4["c = 2/7: 1 % słabo pasuje, nie jest wykluczone"]
    D --> D1["STO daje tu to samo co Einstein"]
    classDef zle fill:#f8d0d0,stroke:#a33,color:#000
    classDef otw fill:#fbeeb8,stroke:#a80,color:#000
    classDef ok fill:#cfe8cf,stroke:#373,color:#000
    class B,B1 zle
    class A,B2,C,C1,C2,C3,C4 otw
    class D,D1 ok
```

## 2. Co robimy dalej

```mermaid
flowchart TD
    S["Zrobione: prośby 122 do 126, 15 i 11 w STO"] --> H["Zrobione: hel i deuter z polem kwadratowym"]
    H --> Q["Wynik: 1 % słabo pasuje, 0,5 % pasuje łatwiej"]
    Q --> W["Zrobione: wynik wpisany do STO"]
    Q --> C["Zdecydowane: liczba c zostaje otwarta"]
    Q --> F["Zrobione: nowe obliczenie deuteru; 1 % nie pasuje przy wartościach środkowych"]
    F --> M["Twoja decyzja: scalić prośbę 127"]
    F --> A["Twoja decyzja: czy napisać do autorów o reakcji odwrotnej"]
    P["Twoja decyzja: odblokować płatność na GitHubie"] --> G["Automatyczna publikacja wróci"]
    W --> R["Zrobione: publiczna strona STO aktualna"]
    C --> R
    classDef ok fill:#cfe8cf,stroke:#373,color:#000
    classDef otw fill:#fbeeb8,stroke:#a80,color:#000
    classDef ty fill:#cfe0f8,stroke:#36a,color:#000
    classDef nic fill:#e6e6e6,stroke:#777,color:#000
    class S,H,W,C,R ok
    class Q,F otw
    class P,M,A ty
    class G nic
```

**Hel nie wydał wyroku.** Zależy on od tego, jak jądro deuteru reaguje na masy kwarków, a publikacje podają przeciwne znaki. Pomiary nie wybierają liczby c, więc zostaje otwarta.

Skąd te wnioski: [sesja 71](../FINDINGS/session-71.md), [sesja 70](../FINDINGS/session-70.md), [warianty liczby c](../experiments/R482/WARIANTY-PL.md), [lista decyzji](../experiments/R447/LIST-PL.md).
