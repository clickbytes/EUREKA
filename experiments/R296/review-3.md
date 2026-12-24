# R296 · Third review (corrected texts)

2026-12-24. Separate worker, internal review. check_f45.py replayed (PASS); premise ledger check passes.

Verified by hand, no change needed: both Bell models (tr_B |Phi+><Psi+| = X/2; model 1 has distinct gaps and rho_A = 1/2 + cos(3t) X/2 for the order below; model 2 has sum p_n^2 = 1/2N and repeated gap Delta); the bound ||omega_A - Omega_A||_1 <= K eta (since sum p_n = 1, the difference is sum p_n (rho_A(n) - Omega_A)); the new keys are labelled as in F05 (BDM, EAV, BWE, NQA new; PWW, SML, GPC, SPD, EAG imported).

## Still to change

1. FR71, second paragraph, omits route A. Replace "in two cases." by "in three cases." and replace "The second case needs no weight on states, but its premise is very close to the result." by "The second case needs no weight on states, but its premise is very close to the result. The third: the time average is near that state for every start with bounded weights, if the energy states agree with it on average."
2. premises.json, FR71 "answer", same omission. After "which is close to the result." insert "If they agree only on average, the time average is near it for starts with bounded weights." Then run `python tools/premises.py --write`.
3. F05, Bell model 1: the order of the energies is not stated and cos(3t) depends on it. Replace "energies $0,1,3,7$." by "energies $0,1,3,7$ for $\Phi^+,\Phi^-,\Psi^+,\Psi^-$."
4. FR71 run line: add a link to this review and replace "the last corrections were not reviewed again" by "a third review checked them" (after fixes 1-3).
