# Ledger 2: second consistency check (R447, R453 to R479, sessions 62 to 67)

Paths are relative to the repository. E/ = experiments/. Read-only; nothing in the repository was changed.
Not reread: sources, STO, check scripts.

## A. Stale sentences

A1. Bernus / "excludes N4 by 11 to 13"
1. E/R474/RUN-001.md (result line): "it excludes N4 by 11 to 13 in our translation", no mark anywhere in the file (R479 MUST 1 named it). Fix: append "Withdrawn after R479 (E-434)".
2. E/R476/NOTES.md:10 table row, under a verdict (line 5) with no header mark; withdrawn only at line 18. Fix: append "withdrawn, see Correction" to the row.
3. FINDINGS/session-66.md:10: "it excludes N4 by 11 to 13 in our translation"; withdrawn only at line 17. Fix: add "[withdrawn, see below]" in the cell.
4. E/R474/NOTES.md:7,9,34-35,64: header line 3 says the translation is unsound, the body is unmarked. Fix: put "Withdrawn (R479)" under "## Verdict".
5. FINDINGS/EVIDENCE.md E-429: unmarked line; E-434 and the REVIEW row (REFUTED) do correct it. Acceptable if append-only; no change needed.

A2. 0.31...0.77 / 93 %
6. FINDINGS/EVIDENCE.md E-404: "at most 0.31 to 0.77 of the clock bound"; no later entry names E-404, and its REVIEW.md row (line 435) does not either. Fix: append a dated correction line "E-404: 0.77 is 0.62 (R454; 0.61 with induced mass, R459)".
7. E/R449/NOTES.md:136,139 (and 75): the correction section itself still gives 0.77 and "about 93 %"; R449 has no note pointing to R454. Fix: one line "R454 replaces these by 0.62 and 76 % (84 % with induced mass)".

A3. Free field / independence of C without the induced mass
8. E/R452/NOTES.md:18: "0.30 to 0.62 of N5 ... only for a fraction of the field's phases", no free-field caveat. Fix: add "(free field; induced mass neglected, R459/R463)".
9. FINDINGS/session-62.md:10: "portal: 10 % ... 76 %", no caveat (session 63 corrects it). Fix: add "free field; see session 63".

A4. "would rule out the simple field models": none found uncorrected (session-62.md:15 corrects it).

A5. BBN shift
10. E/R463/NOTES.md:131 (After review, item 3): "-28 % to -36 %" and "about 1.3 to 1.4 times", superseded by R469 integration (-25 %, -31 %; 1.1 to 1.3 for c = 0). Fix: add "superseded by R469/R471".
11. E/R469/NOTES.md:74: proposed premise "about 1.3 times", against the accepted range 1.11 to 1.32 (line 93). Fix: "1.1 to 1.3 times".

A6. "above the upper edge / the window bites": E/R469/NOTES.md:8 and :68 still say it; header (line 3) and line 91 mark it. Low priority; no other place found.

A7. Earth charge / -0.093
12. E/R447/LIST-PL.md:43: "(0 w jednym, -0,093 w innym)" without saying the Earth value is -0.081 (R470). See C.
13. E/R465/NOTES.md:72 and E/R466/review.md:52: "N4 sits at c = -0.093 ... the Earth does not source the field", still called "open question, not a finding" (R465), unmarked after R468/R470. With c = -0.093 the Earth charge is -3.4e-4, not zero. Fix: dated line "answered by R468/R470; the cancellation target is -0.081". E-420 carries the same wording (append a correction).
14. E/R466/review.md:54-55: "0.081 is R448's rough Earth value of the same quantity" as DD's 0.093; R468 shows they differ by the composition term. Fix: same dated line.

A8. Reading A of R468 quoted elsewhere as a finding: none found.

A9. Passage B
15. E/R461/proposal.md:39,47: still headed "Pending review R459" with "Proposed text"; "not ready" appears only at line 119. Fix: put "NOT READY, see the note at the end" under "## B.".

## B. Conflicts and definitions

Largest shift per unit excursion, linear field (beta per reduced Planck mass):
- 5.6e-5: Be-Ti toward the Sun alone, |central|+2 sigma, range >> 1 AU (R468).
- 6.5e-5: same at range exactly 1 AU (R474).
- 5.4e-5 (R468 table): lunar ranging (Viswanathan) alone, d_g retuned.
- 5.4e-5 (R473/R478): two-parameter fit, hard limits (same number, different definition).
- 3.1e-5 (3.15): joint chi-square, delta chi2 = 4 (R473/R478). Also 4.1e-5 = MICROSCOPE + Be-Ti only.
- 5.3 to 7.3e-5: spread of single tests (R470).
- 6e-5: rounded headline from R468/R470.
Problem: R476:9 "in force", R475 proposal:9 and the summaries give "about 6e-5", and R475 cites R473/R478, which give 5.4e-5 (hard) and 3.1e-5 (joint). Nothing is wrong as an upper bound, but the two-parameter case is better quoted as 5.4e-5. Fix in R475 note 1: "about 6e-5 (single test); 5.4e-5 two-parameter hard limits, 3e-5 joint".
"2e-5 not excluded" = 0.38 x 5.4e-5 (1.2e-5 joint), for a decaying field with N10's floor. FINDINGS/session-66.md:15 still says "survives"; R473 line 63 changed it to "not excluded; no model shown". Fix accordingly.

BBN factor: 1.32 (0.8 MeV) and 1.11 (0.07 MeV), c=0, C=0.25, lower edge; 1.44/1.15 portal; 1.8/1.5 upper edge; first-order "1.3 to 1.4" (R466) superseded (item 10). Annihilation shift: -30 % (E-421), -28 % (R466), -25 % (R469, in force).
I_e: 0.186/0.187 (neutrinos decoupled), 0.131 (neutrinos at photon T), 0.337 (omitted). Stated; no conflict. (R449's "0.337" is c+f_E, unrelated.)
f_E: 0.048 free nucleon (right for cosmic baryons, R463; wrong for the Earth), 0.081 Earth u,d with binding (in force), 0.083 STO reviewer, 0.093 DD bulk coefficient, 0.13 to 0.14 with strange. No unflagged conflict in force.
N5 with strange: 1.09 to 1.11e-16 (envelope 1.08 to 1.12; BMW 1.095). Consistent.
N12 drift: 0.30 (lower edge) vs 0.31 (maximum) flagged; 0.62 vs 0.61 (free vs induced mass).
STO branch tests: 218 (E/R447/NOTES.md, LIST-PL.md:8) vs 220 (SUMMARY-PL.md:45, after R455). Fix: 220.
Number of reviews of the branch: "Trzy" (SUMMARY-PL.md:45) vs "dwie" (:37, different scope unstated) vs "druga" (LIST-PL.md:34).

## C. Polish texts

SUMMARY = E/R467/SUMMARY-PL.md; LIST = E/R447/LIST-PL.md. All evidence IDs cited exist.

C1. SUMMARY:82 "jedenaście możliwych „ratunków”) i żaden nie działa (E-428)." Overstated: two are not decidable (R1c, R3; E-433).
-> "z jedenastu możliwych „ratunków” dziewięć nie działa, a dwóch nie da się rozstrzygnąć, bo STO nie opisuje ukrytego sektora (w tym produktów rozpadu pola); żadnego ratunku STO nie podaje (E-428, E-433)."

C2. LIST:18 "STO nie zawiera przez to żadnego fałszywego zdania. Granica z Oklo już w nim była, tylko poza główną tabelą." No longer true as a general statement (items 9 and 10).
-> "W sprawie Oklo STO nie zawierało fałszywego zdania: granica już w nim była, poza główną tabelą. Później znaleźliśmy w STO inne zdania, które wymagają poprawki (punkty 9 i 10)."

C3. SUMMARY:73 (row 7) "Model kopii (poza STO) daje ciemną energię i dryf naraz" (same idea in E/R457/NOTES-PL.md:14). Contradicts the held page: the size of dark energy is put in by hand.
-> "Model kopii (poza STO) może dać powolny dryf, ale nie tłumaczy ciemnej energii (jej wielkość trzeba wpisać ręcznie) i wymaga od grawitacji współczynnika mniejszego niż 10⁻³⁸."

C4. SUMMARY:71 (row 5) "przy drugim kilkanaście procent lub więcej." In force: 7-12 % at C = 0.25, 27-42 % at C = 1.
-> "Przy jednym odczytaniu STO efekt wynosi około 2 % (przy najmniejszym sprzężeniu), przy drugim od 7 do 12 %, a przy silniejszym sprzężeniu od 27 do 42 %."

C5. SUMMARY:80 (row 9) "obniża wartość pola kwadratowego o około 25 % ... przesunięcie jest 1,1–1,3 razy większe." Holds only for the smallest C, c = 0, lower edge; also LIST:52.
-> "Przy najmniejszym dopuszczonym sprzężeniu (i gdy zmienia się tylko v) anihilacja obniża pole o około 25 %; przesunięcie przy nukleosyntezie jest wtedy 1,1–1,3 razy większe. Przy silniejszym sprzężeniu efekt jest większy."

C6. SUMMARY:69 (row 3) "Dzisiejsze zegary do tego sufitu jeszcze nie doszły." and LIST:27 (same). Overstated (R456 M2): depends on 1 + w0.
-> "Dzisiejsze zegary nie doszły do sufitu tylko wtedy, gdy ciemna energia jest bardzo bliska stałej (1 + w₀ poniżej 0,30 dla portalu); sufit zakłada też brak ekranowania i ustaloną liczbę c."

C7. SUMMARY:68 (row 2) "Granica z Oklo jest 47 razy mocniejsza niż z zegarów" (also LIST:16). A reader takes it as a limit on today's rate.
-> "Jeśli zmiana była równomierna przez 1,8 mld lat, granica z Oklo jest 47 razy mocniejsza niż z zegarów (tylko dla dwóch lekkich kwarków)."

C8. SUMMARY:79 and :82 "Pomiary spadku ciał ... byłyby przekroczone około 100 000 razy" / "Wykluczona jest zmiana rzędu procenta". Premises partly missing; "wykluczone" applies to the scenario, N4's own conditional sentence stays true.
-> "Granice z pomiarów spadku ciał byłyby przekroczone około 100 000 razy, o ile stałe elektromagnetyczne i Yukawy są niezmienne, pole działa na odległość co najmniej Ziemia–Słońce i nic go nie ekranuje. Samo zdanie N4 (warunek konieczny) pozostaje prawdziwe."
and "do około 2 × 10⁻⁵) pozostaje możliwa." -> "do około 2 × 10⁻⁵) nie jest przez te pomiary wykluczona; nie pokazaliśmy modelu, który by ją dawał."

C9. LIST:51 (item 9) "Zostaje pole kwadratowe (N12)." Reads as if N12 passed free fall.
-> "Nie dotyczy to pola kwadratowego (N12), dla którego swobodny spadek odrzuca część przypadków, więc też nie jest ono potwierdzone."

C10. SUMMARY:72 (row 6) "nie da się powiedzieć, czy dogoni Oklo za rok, czy za szesnaście lat." Reads as if 16 years were a ceiling.
-> "W zakresie opublikowanych wartości czułości wychodzi od roku do 16 lat; dla mniejszej czułości dłużej."

C11. SUMMARY:95 "Wszystkie te błędy wykryli niezależni recenzenci". Not backed: the Oklo error's correction (R439) does not name a reviewer; R439/R444 show a recheck.
-> "Błędy wykryto przy ponownym sprawdzaniu, w większości przez niezależnych recenzentów, zanim cokolwiek trafiło do STO."

C12. SUMMARY:101 "Trzy recenzje, testy przechodzą (220)" and LIST:8 "(218)". -> LIST: "Testy przechodzą (220)". SUMMARY: state the count that matches the records, e.g. "Dwie recenzje gałęzi (R451, R460), testy przechodzą (220)". R460 did not run the document build.

C13. Contradicting recommendations on publication: LIST:9 (row 2) "Tak, najlepiej po punkcie 1" (local CI) vs SUMMARY:102 "najpierw odblokować płatność; wtedy publikacja ruszy sama."
-> one text in both: "Tak, po punkcie 1; najlepiej po odblokowaniu płatności, a jeśli to potrwa, z lokalnego CI."

C14. SUMMARY:104 "Tekst jest gotowy: [propozycja]". The linked file also holds the unready passage B.
-> "Gotowa jest tylko część A propozycji (o suficie); część B nie jest gotowa."

C15. LIST:43 "(0 w jednym, −0,093 w innym)" -> "(0 w jednym, −0,093 w innym; dla Ziemi właściwa wartość kompensacji to −0,081, R470)".

Minor: LIST:1 title says "po sesjach 58–60" but runs to 66; SUMMARY's decision numbers 1-4 differ from LIST's 1-10 (HANDOFF cites "items 1 and 9" of LIST).

## D. Bookkeeping

All 27 IDs E-408 to E-434 have an EVIDENCE line and a REVIEW row. Statuses used: CONDITIONAL (26) and REFUTED (E-429). No row is NEEDS_REVIEW. No missing or invalid status.
Review-column text out of date:
- E-420: "the N4 consequence is an open question" (answered by E-423/E-425).
- E-430: "None; built from reviewed notes": R475 also cites R474, whose translation was refuted, and the proposal itself is unreviewed.
- E-431, E-432: do not mention that R476/R477 carry the R479 correction.
- E-404 (outside the range): does not mention R454 superseding 0.77.
EVIDENCE lines E-409, E-413, E-428 say "Not reviewed" and were reviewed later (E-414, E-419, E-433); fine if append-only.
