# R614 · Score sheet of the sealed numbers in the sibling labs

E-570 · 2026-12-27 · Roadmap 24, fourth step of decision 30. The sibling labs are read at their current commits and are not changed. Their numbers are **inputs here, not evidence of this lab**.

**Question.** For each number that a sibling lab has sealed or registered, how many standard errors separate it today from the measurement that the lab itself names?

**Test.** One row per sealed number: lab, commit, identifier, the number with its error, the measurement and its value as the lab quotes it, the pull recomputed by a script, and the lab's own status word. For the six rows with the largest pulls the measured value is also checked against its primary source.

**Fails if.** A recomputed pull differs from the lab's stated one by more than 0.2; the row is then flagged, not corrected in the sibling lab.

**Limits known in advance.** Correlated rows (one test behind several numbers) are marked and not counted twice. A pull says nothing about whether the prediction was derived soundly.
