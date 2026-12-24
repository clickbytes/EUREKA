# R346 · The disputed clock bound

2026-12-24. Status: protocol, frozen before execution. Roadmap 6 in the [decision log](../../docs/roadmaps/DECISIONS.md). Reserved evidence: E-301.

**Dispute.** STO's N5 bounds the drift of v/Lambda_QCD by 8.4e-17 per year. EUREKA (R302, R316) got 1.04e-16, because the published input seems to have had a quark-mass part removed already. STO would then remove it twice.

**Known in advance.** Both numbers and the reason for the doubt. Not known: what the published papers did.

1. F01 · Open the papers that give the drift of the electron-to-proton mass ratio used by N5, and the one on the caesium sensitivity. Quote what was subtracted, with place.
2. F02 · Write the caesium frequency in terms of alpha, m_e/m_p and the quark masses. Derive the drift of v/Lambda_QCD under STO's premises (alpha held fixed, all Yukawa couplings fixed), once from the frequency ratio itself and once from the published drift of the mass ratio. Both routes must agree if the subtraction is understood.
3. F03 · Verdict: 8.4e-17, 1.04e-16, another number, or unresolved. Use the same confidence rule as N5 and name it. Give the spread from the nuclear sensitivity coefficients.

**Fails if** the papers do not say what was subtracted. Then the verdict is "unresolved" and the weaker bound stays.

## Rules

The claim and hoped-for outcomes are known in advance, so this is a test and not a blind derivation. STO is read at its pinned commit and not edited. Exact or symbolic work only, no simulation. Numbers only from opened sources. No statement is called new without a described search. A target ends when it is proved, refuted by an explicit model, or blocked by a named missing premise. Failed attempts stay in the record. A separate worker reviews; a conclusion about STO needs two reviews.
