# R321 second review (independent)

The derivation was done before opening review.md. STO was read, not edited. No new numerics were run.

**Verdict.** k > 0: survives, under a sharper end condition. "The sign of the curvature is the only claim data can contradict": refuted as stated; it holds only as "the only model-independent one found so far".

## 1. Identity and premise

- R = 6(Hdot + 2H^2 + k/a^2) and int a^3 R = 0 give k int a dt = int a^3 H^2 dt - [a^3 H]. Correct. No Friedmann equation is used.
- <R> = 0 does follow from global O5: the trace is -R + 4 Lambda = kappa T, so Lambda = kappa<T>/4 is the same statement as <R> = 0. T is everything on the source side except Lambda, including -4V of a field; a constant moved between V and Lambda changes nothing (STO C2). It does not follow in the local version (C5), nor automatically if new physics at a cut or bounce changes the field equation.
- Exact condition: [a^3 H] <= 0 (not contracting at the start, not expanding at the end), plus H not identically zero. A static empty flat history with cut ends has <R> = 0 and k = 0.

## 2. Is it trivial?

No. Finite 4-volume does not give k > 0, nor even compactness (finite-volume hyperbolic spaces can have cusps). A flat torus or a compact hyperbolic space has finite volume, and the identity excludes both under the end condition. For a homogeneous infinite space the average per comoving volume is still defined, and the identity uses only int a^3 dt; finite spatial volume is demanded by sequestering (lambda), not by the identity. STO review.md (R11) already states the flat-torus point for its fluid cases.

## 3. Inhomogeneity weakens it seriously

For a geodesic, hypersurface-orthogonal flow with lapse 1: R = 3R + theta^2 + K_ij K^ij + 2 d theta/dt, hence
int sqrt(h) 3R = int sqrt(h) (2 theta^2/3 - sigma^2) - [2 sqrt(h) theta].
(FRW reproduces the identity above.) With shear the right side has no fixed sign. A real collapse with black holes is not a small perturbation of FRW, and this foliation breaks down there. No counterexample with ordinary matter was constructed; the status is open, not refuted. Also, measured Omega_K describes the observed region; reading it as the global sign assumes homogeneity beyond it.

## 4. Other contradictable claims

- With the one-canonical-field premise, w < -1 contradicts (NOTES F02 lists it, so the headline "only" conflicts with the table).
- With a chosen potential, closure may fix a relation among w0, Omega_DE and Omega_K (NOTES F04, F05; not derived). That is contradictable in principle.
- Ordinary fluids alone give Lambda < 0 and cannot accelerate. That version is already contradicted by the observed acceleration. The viable theory needs an extra field that is not specified.
- Recollapse time: no prediction, not testable. The H8 bound and the sign of Lambda_res: not separately observable.
- Exact flatness can never be established by data, so only a detection of open space (Omega_K > 0) can contradict k > 0.

## Errors and fixes

1. NOTES result, "the only claim a measurement can contradict": overstated. Fix: "the only claim independent of a dark-energy model that we found".
2. "Regular or suitably cut ends": "regular" does not suffice (a regular cut taken while expanding has the wrong sign). Fix: state "not contracting at the start, not expanding at the end", and "expands at some time".
3. "For ordinary fluids Lambda < 0 and it recollapses" omits that such a universe cannot accelerate today. Fix: say so next to it.
4. "Closed space" can be read as "compact". Fix: "positively curved".
5. The result sentence does not say that real structure is uncovered beyond "homogeneous". Fix: add that shear can remove the fixed sign (section 3).

The accepted sentence of review.md inherits errors 1 to 3. The rest of NOTES (premises P1 to P5, the cut discussion, prior-work credit to Kaloper and Padilla) holds up.

## Replacement wording

"STO's global closure, which its author has not adopted, forces space to be positively curved in a simplified universe that is the same everywhere, has a finite space-time volume, expands at some time, and is not contracting at its start or expanding at its end. Finite volume alone would not do this: flat or negatively curved space can be wrapped up to a finite size, and the closure condition still rules it out. The argument does not yet cover the real, lumpy universe, where uneven stretching could remove the fixed sign. Among predictions that need no particular dark-energy model, the only one we found that data could contradict is this curvature sign: a secure detection of open (negatively curved) space on the largest scales would contradict it, and present data do not decide. Ordinary matter and radiation alone cannot produce today's acceleration here, so a fading dark-energy field is also needed, and once one is specified further tests may follow."
