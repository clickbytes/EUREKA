# R425 review (independent; rederived, sources opened 2026-12-25)

**Verdict.** The bound holds under the stated premises plus the fixes below. The trace formula is in Lloyd v1; the proof with conditions is not. `check.py` passes (it does not test the virial step for a quantum body).

**Rederivation.** Each orthogonal step takes at least πħ/(2(E−E0)), so K steps give K ≤ 2(E−E0)τ/(πħ) ≤ 2Eτ/(πħ) if E0 ≥ 0. Momentum and energy conservation give I″ = 2(E−L), hence Eτ = ħΦ + ½ΔI′. So K ≤ (2/π)(Φ + B/ħ). K counts steps (K+1 states, repeats allowed).

**Sources.**
- Lloyd v1, eq. (2): "# = 2Et/πℏ = (−2/πℏ)∫T^a_a dV", signature (−,+,+,+). Then "less than or equal to −2/πℏ times the integral of the trace" over any volume. His E is measured from the ground state, but −∫T is total energy: the equals sign needs E0 = 0 and von Laue, which he does not give.
- Withdrawal: v2/v3, 2012, "superseded by 1206.6559 ... Substantial results ... appear in corrected form". v4 of that paper has no "trace" at all.
- Margolus–Levitin, section 3: "a system with total relativistic energy Er cannot pass through more than 2Er tr/h different orthogonal states in time tr", conditional on "our non-relativistic analysis is valid in the rest frame". Quoted correctly in the notes.

## MUST
1. **Premise 4 is false for any free quantum body.** Its centre of mass spreads, so I′ grows like τ⟨P²⟩/M and there is no exact period. Fix: keep the identity, say B is not bounded for all τ but B/(Eτ) is about ⟨P²⟩/(Mc)², negligible for a slow centre of mass. Drop "zero over a full period" or say "for the internal motion". The same applies to "bounded" in any STO sentence.
2. **Wording "passes through at most N distinguishable states" is wrong.** A two-state oscillator visits 2 states and makes unlimited steps as τ grows. Say "successive changes to an orthogonal state". For long runs of mutually different states the factor is 1/π (asymptotically), not 2/π.
3. **Do not use the proposed STO sentence.** It lacks: upper bound only, rest frame, flat space, orthogonal, end term, c² and τ; it cites Lloyd without the withdrawal; O2's sum is divided by Mc², and O2 is open for quantum fields. Use:
   > For an isolated quantum body in flat space, of bounded size and with vacuum energy zero, known limits give an upper bound, not an equality: in its rest frame it can change into an orthogonal state at most about (2/π)∫(−T) d⁴x/ħ times in succession, up to end terms (the energy bound: Margolus and Levitin 1998; the step to the trace uses von Laue's theorem, assumed here for quantum fields; Lloyd stated the trace form in quant-ph/0505064v1, 2005, later withdrawn).

## SHOULD
4. "Never an equality law" (F04): too strong, since levels 0 and ħΩ with E0 = 0 saturate it. Say "not an equality in general".
5. Cycle bound K/(K−1): add "at equally spaced times" (Margolus–Levitin assume a constant rate; uneven spacing is not proved here).
6. Several clocks: "energies add" needs non-interacting clocks, and the sum counts ticks of separate clocks, not states of the body. For N equal clocks the joint state reaches orthogonality only after π/Ω, whatever their offsets: K is N times below the bound.
7. Moving frame: add to premise 1 "rest frame (zero mean momentum)". In a moving frame E and time both grow and motion alone makes new orthogonal states (M–L count 2(Et−px)/h). Lloyd's claim that the tick count is a scalar is not a safe premise.
8. Add from 1206.6559v4: its "op" is redefined as average phase π/2 "whether the system moves to an orthogonal state or not". So the corrected paper counts phase, not distinguishable states. This strengthens the notes.
9. `check.py` comment "odd ticks: back to start state" is reversed: odd ticks are orthogonal to the start.

## Attacks that failed
- Photon packets: free Maxwell trace vanishes as an operator, cross terms with the vacuum included. Steps every π/(2ω) are orthogonal while the packets stay coherent, and saturate the bound with E = ħω. I″ = 2E, so confinement is exactly what fails. Superposing two two-photon states of different frequency also works without the vacuum (E0 = 0 is still the vacuum).
- Ground state versus zero: the inequality only needs E0 ≥ 0. A negative vacuum or Casimir energy would break the second step; premise 2 excludes it.

Not checked: Giovannetti et al., Okuyama et al., Jordan; the QED anomaly in the photon example.
