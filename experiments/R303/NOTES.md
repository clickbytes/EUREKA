# R303 · D6 · Nuclei and particles: notes

2026-12-24. [Plan](PLAN.md). Cards: [translation/D6.json](../../translation/D6.json). Checks: [check.py](check.py). STO pinned at `27f8d86`.

## Common premises

Units ħ = c = 1. Fixed: α, Yukawa couplings, pure numbers, and Λ, the low-energy three-flavour strong scale. Heavy quarks are already integrated out into Λ. For a quantity Q, `f_Q = d ln Q / d ln v` at fixed Λ. Dimensional analysis with no other scale gives the response (f_Q, [Q] - f_Q, 0). For two masses this gives d ln(m_A/m_B) = (f_A - f_B) d ln(v/Λ), the statement of STO S2. It needs no linear form aΛ + bv.

**The held-fixed choice matters.** If the high-scale strong coupling is fixed instead, Λ moves with v through heavy-quark thresholds. R298 F01 and F02 (one loop, same repository) give a_Q = 2/9 + (7/9) f_Q for masses. Then differences between two masses are 7/9 of those on the cards. Pairs that are blind stay blind. Responses against M change.

## F01 · D6-01 proton mass

Premises: STO S2 (m = aΛ + bv), A1 and A2 (the two parts are the anomaly and classical terms of the trace), N1, N5.

1. Only v and Λ carry dimension here, so m_p = Λ F(v/Λ). This is exact under the premises.
2. f_p = v ∂ ln m_p/∂v. With m_p = aΛ + bv this is bv/(aΛ + bv).
3. The linear form is an approximation at large shifts. Chiral perturbation theory has a term in m_q^(3/2) (standard result, source not opened). f_p as a logarithmic derivative is still well defined.
4. m_e/m_p: (1 - f_p, f_p - 1, 0).

Value: f_p = 0.048, Damour and Donoghue (arXiv:1007.2792), PDF opened, eq. 58 to 64 region. It is the σ term of the u and d quarks, 45 MeV (their eq. 61 text) over the nucleon mass. STO bridges N5 quotes it.

Status RESPONDS: the formula m_p = aΛ + bv holds two scales, v and Λ, and m_e/m_p moves. Held fixed matters: see above.

The strange quark. 0.048 is the u, d term only (45 MeV; Damour and Donoghue eq. 64, footnote 11 and sec. 10). They put the strange term in the chiral-limit mass because it is isospin-blind and does not break the equivalence principle. That reason does not apply to m_e/m_p. The cards' f_p, at fixed three-flavour Λ and fixed Yukawas, is (σ_πN + σ_s)/m_p at leading order (Feynman-Hellmann). FLAG 2024 (arXiv:2411.04268, eqs. 444 to 447, PDF text opened); sums and divisions are ours, errors in quadrature, m_p = 938.272 MeV (NIST CODATA 2022, opened):

| N_f | σ_πN (MeV) | σ_s (MeV) | f_p | 1 - f_p |
|---|---|---|---|---|
| 2+1 | 42.2(2.4) | 44.9(6.4) | 0.093(7) | 0.907(7) |
| 2+1+1 | 60.9(6.5) | 41.0(8.8) | 0.109(12) | 0.891(12) |

The symbolic responses do not change. STO is silent on the value of f_p, a QCD matrix element.

## F02 · D6-02 pion mass

Premise: Gell-Mann-Oakes-Renner at leading chiral order (standard result, source not opened). STO gives no premise for it.

1. m_q = y_q v/√2. The condensate is -B Λ³ and f_π = c Λ, with B and c pure numbers in the chiral limit.
2. m_π² = (m_u + m_d) B Λ³/(cΛ)², so m_π ∝ (vΛ)^(1/2).
3. Response (1/2, 1/2, 0). Against f_π, which is in the formula: m_π/f_π is (1/2, -1/2, 0). Extra row, a second species: m_π/m_p is (1/2 - f_p, f_p - 1/2, 0).

Status RESPONDS: the formula holds two scales, v in the quark masses and Λ in the condensate and f_π. Limits: the dependence of the condensate and f_π on m_s/Λ is neglected; m_s follows v and is not suppressed by m_u, m_d, so 1/2 is the two-flavour leading order at fixed two-flavour scale. Next chiral orders shift 1/2 by corrections of order m_q/Λ (memory). The charged pion has an electromagnetic mass part, neglected. m_π is not of the form aΛ + bv; S2's ratio rule still holds with f = 1/2.

## F03 · D6-03 deuteron binding

Premise: B_d = m_p + m_n - m_d is a definition. STO gives no premise for the nuclear force.

1. B_d is a mass, so B_d = Λ G(v/Λ) and the response is (k_d, 1 - k_d, 0).
2. B_d/m_p: (k_d - f_p, f_p - k_d, 0). B_d/m_e: (k_d - 1, 1 - k_d, 0).

Source opened: Berengut, Epelbaum, Flambaum, Hanhart, Meißner, Nebreda, Peláez, arXiv:1301.1738 (Phys. Rev. D 87, 085018), text of the PDF. Eq. 4.1: K_deut^q = d ln B_d/d ln m_q = -0.86 +0.45 -0.50 (chiral EFT, N2LO). Earlier values quoted there: -2.8 ± 1.2 (eq. 4.2), -2.9 ± 1.8 (4.3), -7 ± 6 (4.4). Their text says the uncertainties are strongly magnified by large cancellations between the ρ and ω contributions. The spread between papers is wide, so the card keeps the symbol k_d. Setting k_d = K_deut^q assumes the Λ held fixed is theirs and only the u, d mass acts.

With the eq. 4.1 central value and the u, d value f_p = 0.048: B_d/m_p responds with about -0.91, B_d/m_e with about -1.86. With f_p = 0.093 the first is about -0.95; 1 - k_d and k_d - 1 do not contain f_p, so B_d/m_e stays -1.86. Under the other held-fixed list k_d becomes 2/9 + (7/9) k_d ≈ -0.45 (applying the R298 rule, derived there for masses, to the binding energy).

The own objective form is B_d/m_p, with the two scales v and Λ; B_d/m_e is an extra row. Status RESPONDS, resting on outside nuclear theory for k_d ≠ f_p. Without that input the card would only be a symbol.

## F04 · D6-04 muon lifetime

Premise: tree-level Fermi theory, 1/τ = G_F² m_μ⁵/(192π³), G_F = 1/(√2 v²) (standard result, source not opened). STO gives no premise for the weak interaction.

1. τ ∝ v⁴/m_μ⁵ and m_μ = y_μ v/√2, so τ ∝ 1/v: (-1, 0, 0), dimension -1.
2. m_μ τ = 1536 π³/y_μ⁴: a pure number. Blind.
3. Optical clock, ν ∝ α² m_e: ν τ is (0, 0, 0). Blind. (Relativistic and recoil corrections depend on α and, very weakly, on m_e/M_nucleus.)
4. Caesium, ν_Cs ∝ g_Cs α² (m_e/m_p) R_∞ (standard result, source not opened): (2 - f_p + k_g, f_p - 1 - k_g, 0). k_g is the unknown response of the nuclear g-factor.
5. ν_Cs τ: (1 - f_p + k_g, f_p - 1 - k_g, 0).

Status SILENT (strict reference rule): the formula's own quantity m_μ τ does not respond, both G_F and m_μ carry only v, and STO gives no premise for the law. The caesium row is an extra row: a muon lifetime quoted in SI seconds would follow v/Λ, the same lifetime counted by an optical clock would not. That movement belongs to the caesium clock. No published bound from muon lifetimes was looked up.

Limits: the m_e²/m_μ² phase space factor is a Yukawa ratio and is fixed. Radiative corrections depend on α and that ratio. Higher-order hadronic effects are neglected.

## F05 · D6-05 neutron-proton difference

Premises: m_n - m_p = q - e, with q from m_d - m_u and e from electromagnetism. STO's S2 form; α fixed.

1. q ∝ (y_d - y_u) v times a nucleon matrix element taken as constant. e ∝ α Λ at leading order.
2. d ln(q - e)/d ln v = q/(q - e); d ln/d ln Λ = -e/(q - e).
3. Own form, over m_p (in the formula): (q/(q-e) - f_p, f_p - q/(q-e), 0). Two scales: v in q, Λ in e and m_p. Extra row: (m_n - m_p)/m_e is (e/(q - e), -e/(q - e), 0).
4. Symbol clash: q here is the quark part in MeV. In D8-04 q is the share; D8's q equals q/(q-e) of this card, about 1.6 to 1.7.

Numbers: e = C_p - C_n = 0.63 - (-0.13) = 0.76 MeV (Damour and Donoghue eq. 67, after Gasser and Leutwyler; opened). m_n - m_p = 1.29333251(38) MeV (NIST CODATA 2022 page; opened). So q = 2.05 MeV, q/(q - e) = 1.59, e/(q - e) = 0.59. No uncertainty on e is given in eq. 67.

Second source, opened: BMW, arXiv:1406.4088: QCD 2.52(17)(24) MeV, QED -1.00(07)(14) MeV, QCD/QED = -2.49(23)(29). The ratio gives e/(q - e) = 0.67 and q/(q - e) = 1.67 (about 1.54 to 1.89, errors in quadrature, our arithmetic).

Status RESPONDS. Limits: the quark-mass dependence of the matrix element behind q (including on m_s) and of e is neglected.

A tension in the source: the same paper's eq. 61 gives a quark part δ = 3.1 MeV from an SU(3) sum rule. With e = 0.76 that gives 2.34 MeV, not 1.29. The card uses e and the measured difference and not δ. With δ = 3.1 and e = 0.76, e/(q - e) would be 0.32. The normalisation of their δ was not checked further.

## Which dimensionless pairs are blind to v/Λ

Blind (equal f): m_μ/m_e; m_μ τ_μ; ν_optical τ_μ; G_F m_e². Also any pair of masses made by Yukawa couplings alone. Not blind: m_π/f_π (difference 1/2); anything that sets a Yukawa-made quantity against a nucleon, pion, deuteron or caesium quantity; m_π/m_p (difference 1/2 - f_p); B_d/m_p; (m_n - m_p)/m_e.

## Observations

- "Higgs-made fraction" (STO S2) is a fraction only for some masses. Here f is 1/2 for the pion, above 1 for m_n - m_p, and negative (estimate) for B_d. S2's algebra is unchanged if f is read as d ln m/d ln v. Candidate transfer note for the STO author. This is Euler's rule for degree-one functions, not new.
- N5 and the strange quark: see the next section.
- N5 caveat (i) on heavy quarks is what R298 computes; the cards state which list they use.
- The muon lifetime card shows that "responds" depends on the named clock.

## Points for the author of STO

Source numbers are from FLAG 2024 (arXiv:2411.04268, eqs. 444 to 447). The sums, ratios and factors are our arithmetic, errors added in quadrature, leading order only. Not a STO result and not searched for as prior work.

- σ_πN, σ_s: 2+1 flavours 42.2(2.4), 44.9(6.4) MeV; 2+1+1 flavours 60.9(6.5), 41.0(8.8) MeV.
- Sum over m_p: f_p = 0.093(7) (2+1) or 0.109(12) (2+1+1).
- N5 uses d ln(m_e/m_p) = 0.952 d ln(v/Λ). Its own premise (every fermion mass follows v, N1) includes m_s, so the factor is 0.907(7) or 0.891(12).
- Bounds on ln(v/Λ) converted through m_e/m_p (quasar H2; also clock rows insofar as they go through m_e/m_p) would weaken by the factor 0.952/(1 - f_p): about 1.05 or 1.07. The conversion used for the Yb+/Cs row was not re-derived here (the caesium g-factor also enters).
- The CMB row varies m_e alone; its number does not change, only caveat (ii). N2 (free fall) is a composition difference, where the strange term largely cancels, as Damour and Donoghue argue.
- S2's "Higgs-made fraction" must be read as d ln m/d ln v: 1/2 for the pion, above 1 for m_n - m_p, negative (outside estimate) for the deuteron binding.
