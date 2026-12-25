# Review of R482

2026-12-25. Independent hostile reviewer. [Recomputation](review_check.py) (ends `PASS R482 review`); the authors' `check.py` passes, including the STO quotes at `2fd8b9ec`.

**Verdict.** The arithmetic holds. The L15 conflict is stated too strongly, and the Polish summary is not even between the variants. Fix both before the owner chooses.

## Numbers, recomputed

| Quantity | R482 | here |
|---|---|---|
| c = (2/9)/(7/9) | 2/7 | 2/7 |
| β_max V0, V1 | 3.93×10⁻⁶, 1.85×10⁻⁶ | the same |
| N4 over β_max V0, V1 (η) | 5×10³ (2.6×10⁷), 1.1×10⁴ (1.2×10⁸) | 5.09×10³ (2.59×10⁷), 1.08×10⁴ (1.17×10⁸) |
| ceilings V0, V1 | 4.87, 2.29 ×10⁻¹⁶ | the same |
| V3 ceiling; over N5 | 6.2×10⁻¹⁵; 50 | 6.2×10⁻¹⁵; 49.9 |
| L15, M_*/M_Pl | 4.1×10⁵ | 4.2×10⁵ (4.1 comes from scaling the rounded 2.5) |

c = 2/7: one loop, Λ_3 ∝ (m_c m_b m_t)^(2/27), so d ln Λ_3 = (2/9) d ln v. Valid for physics below m_c, at one loop, as the note says. V3's N12 entries are fairly labelled estimates.

## MUST

1. **The L15 "conflict" depends on where the coupling is defined.** Damour and Donoghue's d_g is a coupling to Λ_3, the low-energy three-flavour scale (`proofs/trace_coupling.py:13`, "Lambda_3 -> (1 + d_g varphi)"). "Higgs-only coupling d_g = 0" is a consistent definition in those variables (u, d, e masses move, Λ_3 does not). It conflicts with V1 only if "Higgs-only" means a coupling to the Higgs value at high energy, which also moves the heavy-quark masses. In the table row, and in "Verdict" and "What STO would have to change", write: "V1: conflicts if 'Higgs-only' means a coupling to the Higgs value at high energy; then d_g = (2/9) d_h. STO writes d_g = 0 in Damour and Donoghue's low-energy couplings, which is consistent as a definition and corresponds to V0; STO should say which it means."
2. **WARIANTY-PL.md, meaning of c.** "O tym mówi liczba c: o ile rusza się Λ, gdy stosunek v do Λ zmieni się o 1 procent." It does not say against what Λ moves. Corrected: "O tym mówi liczba c: o ile procent zmienia się Λ w porównaniu z masą Plancka, gdy stosunek v do Λ zmienia się o 1 procent."
3. **Gains and costs are uneven.**
   - c = 0, "Zysk": "najłagodniejsze ograniczenia" is false (c około −0,081 is far milder), and the main gain is missing: STO already computes this way (bridges.md:47, bridges.md:52, quadratic_field.py:17, L15). Corrected: "zgadza się z tym, jak STO już liczy w kilku miejscach (wzór dla pola kwadratowego, wiersz o helu, niezależność v i Λ), więc najmniej zdań do poprawy; ograniczenia łagodniejsze niż przy c = 2/7; przy C = 0,25 (najmniejszym, na jakie STO pozwala) okno mas zmienia się o około 2 procent, jeśli ciemna materia nie reaguje".
   - c = 0, "Koszt": "trzeba przyjąć, bez podanego powodu, że coś dokładnie znosi wpływ v na Λ" holds only under the premises of the argument for c = 2/7. Corrected: "jeśli pole dotyka tylko Higgsa (tego STO nie mówi), trzeba dodać drugie sprzężenie, które dokładnie znosi wpływ v na Λ, a nie ma dla niego podanego powodu".
   - c około −0,081: the gain seen in the English note (milder limits; all quadratic-field phases pass free fall; ceiling about 6×10⁻¹⁵) is absent, and so is the cost "no mechanism". Corrected "Zysk": "zgadza się z tym, czego dziś wymaga N4 (po poprawce liczby); dla pola kwadratowego wszystkie przypadki przechodzą test spadania (szacunek)". Corrected "Koszt": "liczbę dobiera się ręcznie pod skład Ziemi i nie ma dla niej mechanizmu; dla pola liniowego nie ratuje: Słońce ma inny skład i nadal je „czuje”; przy zmianie, o jakiej mówi N4, test jest przekroczony około 100 000 razy".
4. **Ceiling row.** "liczby skrajne, w typowych przypadkach granica jest niższa" is wrong: 4,9 and 2,3 are the values for Ω(1+w) = 1, and the product can exceed 1 (at Ω = 0,7, 1+w = 2 the c = 0 value is 5,8×10⁻¹⁶). Corrected: "Największe dzisiejsze tempo zmian stosunku v do Λ, jakie dopuszczają razem test spadania i tempo rozszerzania Wszechświata (pole liniowe; liczby dla Ω(1+w) = 1, gdzie Ω to udział pola, a w opisuje jego ciśnienie; dla ciemnej energii bliskiej stałej granica jest dużo niższa)".
5. **"Możliwe odpowiedzi"** lists three answers for four variants. Corrected: "„Przyjmij c = 0”, „przyjmij c = 2/7”, „przyjmij c około −0,081” albo „zostaw otwarte”. Każdą można uczciwie zapisać, jeśli zostanie nazwana założeniem; przy −0,081 trzeba dopisać, że dla pola liniowego wyklucza je Słońce."

## SHOULD

1. NOTES verdict "V2 contradicts no sentence" contradicts the table (theory.md:183, column V2: "yes"). Write "V2 contradicts no sentence apart from theory.md:183, which every variant does".
2. M_* about 4.2×10⁵ M_Pl (from the unrounded 2.55×10⁵).
3. "50 times N5 at w₀ = 0": write "at Ω = 0.7 and 1+w₀ = 1".
4. Polish: "Dwa pojęcia." introduces three things: "Kilka pojęć."
5. "jej masa nie zależy od v" is unclear when Λ also depends on v: "że jej masa nie zmienia się względem masy Plancka, gdy zmienia się v".
6. "przypadek „tylko Higgs” (L15) jest opisany inaczej niż wychodzi" (after MUST 1): "w przypadku „tylko Higgs” (L15) trzeba dopisać, o które sprzężenie chodzi; przy sprzężeniu przy wysokich energiach wynik jest inny".
7. Argument: add the missing premise "i nie ma nieznanych ciężkich cząstek, które biorą masę od v", and write "Przy tych założeniach, żeby dostać c = 0, ...".
8. "jaka część możliwych przypadków" : "jaka część możliwych chwil drgania pola (przy C = 0,25)".
9. "Przy podanych założeniach (pole liniowe, dalekiego zasięgu, bez ekranowania)": add "stałe α i sprzężenia Yukawy".
10. "Wiersze N2, N3 i N5 ... są takie same": add "(te same liczby; to, co z nich wynika dla samego pola, zależy od c)".

## Holds

- V0's and V1's N4, N9, N10 ratios; V3's ceiling; Ġ/G reach; source-charge ratios 0.66 and 0.92.
- The argument for V1 is labelled as an argument, names its main weakness (premise 1 is not STO's) and says it favours the tighter variant.
- The quoted STO lines.
