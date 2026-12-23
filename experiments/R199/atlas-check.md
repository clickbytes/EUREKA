# R199 · Atlas checks

The [offline chapter](../../atlas/sto.html#R199-F04) compares the two controls in [the run](RUN-001.md). Checked in Chromium 155.0.8059.79 via Playwright. The graph samples display coordinates only. The decision compares integer cross products.

1. Open the downloaded HTML with the browser offline. Search for R199/F04. Check that the two-window view starts at K = 5/4 with only an excluded endpoint. Switch to three windows. At K = 12/11 the sole admissible fraction is 3/8. For each table try Below, At limit and Above. The lower preset fails and the upper one permits an interval.
2. With the slider focused press Home, then ArrowRight 66 times. For integer ticks n = 44 through 110 the budget is n/44. The two-window control must accept exactly n > 55, the three-window control n ≥ 48. All 134 states passed. For each displayed fit the rounded coefficients satisfied both multiplicative bounds with a numerical allowance of 0.0003 for the four-place display. This allowance is only for the interface check. An independent mock DOM replay also passed.
3. At 390 and 1280 CSS pixels all 150 steps and Sources opened in order. All six part links opened, with 5, 5, 6, 3, 6, 5 chapters respectively. Search returned each step once and each study R170 through R199 returned five steps. At 320, 390 and 1280 pixels no article section overflowed horizontally. Offline file navigation produced no external requests or script errors.
4. The first navigation test queried the open chapter before the hash-change handler ran. Inspection showed the expected open state. Waiting for the nested link resolved the race. The narrowest display initially split the third row of the table. Keeping each row together fixed it.

The [first full run](interrupted.txt) ended with process status 143 after the gitlinks line. The [complete repeat](first-verification.txt) on the same research commit returned zero. These checks cover the implemented controls and navigation. They do not validate observations.

After the direct formula was added, all checks above passed again. The expanded comparison at R199/F04 showed no formula overflow at 320, 390 or 1280 pixels. [Revision 2 replay](verification.txt).
