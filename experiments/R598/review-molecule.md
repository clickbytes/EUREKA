# Molecular calibration challenge · a frequency and a signed response need separate support

[Additional frozen question 2](TRANSFER-PLAN.md) · [conditional design](TRANSFER.md) · [mass reader](D6-01.md). Internal clock77 challenge after seeing the Sr budget and the inverse terrestrial envelope. I wrote the separate local gradient card and earlier optical transfer notes. I independently checked the original clock uncertainty table and looked for an experiment having its own quantitative signed sensitivity. Primary manuscript text only, with no raw molecular fit, new source fit, blind claim or authorization to change the theory.

## 1 · What the strontium instrument supplies

[Leung et al., Sec. II, Table I and Sec. III A, pp. 1–3](https://arxiv.org/pdf/2209.10864#page=3) · [Sec. III B, Fig. 5 and Sec. IV, pp. 6–7](https://arxiv.org/pdf/2209.10864#page=6) · [published article](https://doi.org/10.1103/PhysRevX.13.011047). The clock probes the **weakest to deepest** bound $J=0$ levels of the ground electronic potential of $^{88}\mathrm{Sr}_2$, $v_{\rm vib}=62\to0$. Use the positive frequency magnitude. Reversing the direction of preparation changes the signed energy difference, not a positive fractional frequency sensitivity. The counter standard is a free-running Rb oscillator calibrated against GNSS/GPS time. This is different from a simultaneous dimensionless molecular-to-electronic ratio at every source gate.

I transcribed the following Table I price components in fractional units of $10^{-14}$ using the primary article's convention of signed **corrections** and nonnegative uncertainty scales.

| Channel | Correction | Uncertainty |
|---|---:|---:|
| Lattice E1, M1, E2 | +100.1 | 3.4 |
| Lattice hyperpolarizability | −50.8 | 1.9 |
| Probe Stark | +31.5 | 2.2 |
| Thermal radiation | −2.2 | 0.4 |
| Density | −0.6 | 0.3 |
| Quadratic Zeeman | 0 | 0.05 |
| DC Stark, lattice tunnelling, line pulling separately | 0 each | <0.1 each |
| Doppler and chirp | 0 | <1 |
| Scan and fit | 0 | <0.6 |
| Printed total | +77.9 | 4.6 |

The rounded corrections sum to +78.0, versus +77.9 in the total. I retain the reported total. The six explicit uncertainty components in the first six rows cost $\sqrt{20.2625}=4.50139\ldots$ by quadrature. Charging each remaining printed upper cost at its displayed ceiling would put this rounded calculation at $\sqrt{21.6525}\simeq4.6532$. The total 4.6 is consistent with the resolution and the inequality entries. It is not a simultaneous rectangle. Interleaving changed laboratory parameters to quantify shifts. No controlled displacement of the electron mass relative to a fixed molecular potential was applied. The 30 ms operating interrogation and much narrower long-pulse example describe different reader supports.

The weighted absolute result over ten trials on separate days is $31\,825\,183\,207\,592.8(5.1)$ Hz. Its quoted fractional total is $1.6\times10^{-13}$, while the molecular systematic figure alone is about **1.464 Hz** at that frequency. Reporting this smaller number as the total observed absolute-frequency precision would omit the frequency link and statistical components. Reusing the isotope well depth inferred by combining the same line with its upper-state binding record as an independent validation datum would count part of the reader twice.

## 2 · Derivative challenge and two exact branches

Put $Z=\ln(v/\Lambda)$, fixed dimensionless couplings, held extraction of a positive electronic unit and $d\ln m_e/dZ=1$ relative to the strong scale. For nuclear masses $M_A,M_B>0$, a common mass rod, and the same charge derivative convention,
$$
M_{\rm red}=\frac{M_AM_B}{M_A+M_B},\qquad
f_{\rm red}=\frac{M_B f_A+M_A f_B}{M_A+M_B},\qquad
d\ln(m_e/M_{\rm red})=(1-f_{\rm red})\,dZ .
$$
Each share in this expression multiplies the **other** mass in the numerator. For the homonuclear case $M_{\rm red}=M_{\rm Sr}/2$ with the same nuclear share as one Sr nucleus. A neutral atom, proton fraction, atomic mass unit held by an electronic reference and bare nuclear derivative have to be transferred consistently. Atomic electron contributions cannot be added twice. This is a material slope at the held direction. Inferring an X response by moving the isotope label alone changes several inputs, including nuclear size and structure.

In an ideal clamped-electronic potential in electron atomic units, write the vibrational Hamiltonian as $\mathcal H=\chi p^2/2+V$, $\chi=m_e/M_{\rm red}>0$. Take nondegenerate differentiable levels, bound states and a fixed domain. Differentiating the normalized eigenvalue equation shows $\partial_{\ln\chi}E_n=\langle T\rangle_n$, where $T=\chi p^2/2$. Against a held electronic unit with no differential response,
$$K_Z=(1-f_{\rm red})\frac{\langle T\rangle_{62}-\langle T\rangle_0}{E_{62}-E_0}.$$
If the potential or reference moves in these units, add $\Delta\langle\partial_Z V\rangle/\Delta E$ and subtract the log change of the electronic reference in the same units. Diagonal corrections, different atomic denominators, hyperfine sensitivities, nuclear moments, changes of alpha, motion and counting histories must all have assigned transfers. A harmonic well gives half the energy difference in the numerator by the virial theorem. A shallow endpoint can have smaller kinetic energy than the ground vibrational state. Taking a square root of the reduced mass law by itself fixes no gain for this interval.

**Hostile closed form.** To remove any judgment based on the word “vibration”, try the one-dimensional Morse spectrum in the same energy units,
$$E_j=D_e\left[1-\left(1-\varepsilon(j+1/2)\right)^2\right],\qquad
0<\varepsilon(j+1/2)<1,\quad \varepsilon\propto\sqrt\chi.$$
Here $D_e>0$ is fixed during the derivative. For $1/63.5<\varepsilon<1/62.5$ its uppermost bound index is 62. The positive 62-to-0 gap is $62D_e\varepsilon(2-63\varepsilon)$ and its signed derivative relative to $\ln\chi$ is
$$K_\chi=\frac{1-63\varepsilon}{2-63\varepsilon}.$$
The three calibrations $4/253$, $1/63$ and $4/251$ for $\varepsilon$ give $+1/254$, zero and $-1/250$ respectively. Each can have the same measured **one gap** by choosing its own reference well depth, which remains fixed when differentiating. This exact comparator retains level count and order. The three Morse profiles do not all satisfy the published upper binding datum or the remaining spectroscopy. I do not claim a fit of the Sr molecule by them. They disprove one-gap plus level-count determination of the sign. [Beloy et al., Sec. II, pp. 2–3](https://arxiv.org/pdf/1111.3049#page=2) provide primary context for normalized Morse responses and a separate multi-level Sr sensitivity study, including alpha. Their proposed normalized three-state observable is a different reader from this absolute clock.

A stronger challenge attacks a different assumption. Even with the whole static map at one field, adding $\theta(Z-Z_*)W(r)$ to an allowed nuclear potential leaves every frequency and wave function at that calibration unchanged. An external bounded potential shape W with different expectations in the two states shifts the gain by $\theta\Delta\langle W\rangle/\Delta E$ there. A compactly supported W can pick a region where the two densities differ. Choosing $\theta$ of either sign makes the gain larger, zero or reversed locally. This rival removes the **held nuclear and electronic transfer** premise. It would be excluded by independently certified potential derivatives and a finite support budget. It is not an allowed correction after amplitudes have been held.

## 3 · A more sensitive measured transition, with its sign and limitations

[Kobayashi et al., primary manuscript Fig. 1 and Eqs. 1–2, pp. 1–3](https://arxiv.org/pdf/1908.08722#page=3) · [Fig. 4, pp. 4–5 and Methods, “Uncertainty of the sensitivity”](https://arxiv.org/pdf/1908.08722#page=4). The experiment compares the nearly degenerate $^{41}\mathrm{K}^{87}\mathrm{Rb}$ states from $X\,{}^1\Sigma^+(v=86)$ to $a\,{}^3\Sigma^+(v=16)$ in the indicated spin and hyperfine branches at approximately 634.96 MHz. Their coordinate is **electron over proton**, $\mu=m_e/m_p$. They quote $W_\mu=\partial_{\ln\mu}\nu=-9.45(4)$ THz and $K_\mu=-14890(60)$. Using the rounded W and carrier gives approximately −14883 and a cost of 63 from 0.04 THz alone, consistent with the printed rounding. Replacing $\mu$ by $m_p/m_e$ reverses the coefficient sign. The large fractional coefficient has a small carrier denominator. It cannot be attached to a 31.8 THz Sr transition.

Their transition was actually monitored against Cs. The fitted fractional frequency rate is $(-0.44\pm1.47_{\rm stat}\pm0.24_{\rm syst})10^{-10}$ per year. Division by −14890 at fixed gain gives about $(+0.296\pm0.987_{\rm stat}\pm0.161_{\rm syst})10^{-14}$ per year in that paper's $\mu$ convention. The authors report $(+0.30\pm1.00_{\rm stat}\pm0.16_{\rm syst})10^{-14}$ per year and discuss their Cs reference. I used the printed primary text and equations. No independent raw fit, charge intervention or spatial support exists in my replay. The large signed W comes from experimentally constrained **potential calculations**. Their uncertainty estimates come from disagreement of predicted and observed vibrational intervals. This is a more direct quantitative molecular reader than the Sr uncertainty table. The clock run measured a time trend in a ratio and did not impose a known nonzero mass-ratio excursion to measure W itself.

The transfer still needs a material model. If the **additional** calibration is that all relevant nuclear masses move in proton units at the same fractional rate, that the hyperfine residuals follow the same declared law or are separately bounded, and no other independent input varies, the simpler projection would read
$$K_{\rm dwell}=K_\mu(1-f_p)-K_{{\rm Cs},Z}$$
against a common electronic scale. More generally let $F_{\rm KRb}$ be a dimensionless transition after stripping that scale. Then
$$\partial_Z\ln(\nu_{\rm KRb}/\nu_{\rm Cs})=
\sum_{\ell=K,Rb}\partial_{\ln(m_e/M_\ell)}\ln F_{\rm KRb}\,(1-f_\ell)
+\partial_Z^{\rm remaining}\ln F_{\rm KRb}-K_{{\rm Cs},Z}.$$
Here the remaining derivative holds both displayed mass coordinates fixed. Under a pure reduced-mass transfer and no remaining response the nuclear derivative becomes weighted by $f_{\rm red}$ above. The published K cannot be split arbitrarily across the two nuclei or the hyperfine inputs. At a vanishing net slope the channel is dark. A free site-dependent link can produce any desired positive record.

## 4 · Conditional magnitude and controls

For the common weak Newtonian inverse branch only take the [held envelope of Q1](TRANSFER.md) $|\Delta Z|\le S=1.71758\times10^{-21}$ between the stated surface and asymptotic field. This bound uses an externally supplied Earth potential and a particular material mapping of the Ti–Pt differential test. Equality of clocks on Earth poses a smaller aperture. The transfer is dimensionless, needs an independently held signed charge difference, and does not apply undiluted to an independently screened laboratory source. I replayed the parent price from $|D|=2.4677831\times10^{-12}$ and $U_\oplus=6.96\times10^{-10}$. Absolute charges are unnecessary for this product **given** the source law. The local sign of the clock still needs $K_Z$ and the gradient sign.

- Even with a declared unit gain the Sr systematic scale divided by S is about $2.68\times10^7$. If a design explicitly assumes a harmonic well, $f_{\rm red}=0.1$, an electronic reference and no remainder, the gain is +0.45. This prices a maximal ideal shift of $7.73\times10^{-22}$ and costs a factor of about $5.95\times10^7$ against $4.6\times10^{-14}$. Both the material share and the harmonic continuation are conditional. The paper does not hold them.
- To illustrate what a *signed* K–Rb contract could do, stipulate $K_\mu\in[-14950,-14830]$ on an independent simultaneous support, $0.85\le1-f_{\rm red}\le0.95$ on a declared common nuclear branch, and residual molecular plus signed-reference gain bounded in magnitude by 100. These are illustrative registration prices, not published joint intervals. This gives
$$-14302.5\le K_Z\le-12505.5,\qquad
|\Delta\ln Y|\le14302.5 S\simeq2.46\times10^{-17}$$
for that amplitude envelope if the bounds hold across the field path. The before-nuisance extrema follow from $14950(0.95)=14202.5$ and $14830(0.85)=12605.5$. Multiplying a fractional-ratio scale near 635 MHz by $2.46\times10^{-17}$ gives only about $1.56\times10^{-8}$ Hz even on this full excursion design. This remains conditional on maintaining the level derivative across the entire support. It is not the measured drift in Hz per year or an exclusion on time variation. In particular, a full terrestrial potential-depth budget divided by one year would assume a modulation trajectory that was never specified.

An upper cost on a ratio's multiplicative gain can be fully common and disappear from a contrast. For two logarithmic ratio readings with error covariance V, gain drift charges $V_{11}+V_{22}-2V_{12}$ in variance. With a deterministic signed difference support use the same common underlying nuisance realization at both epochs. In theory propagation a shared transfer uncertainty on a constant K multiplies the field **difference** only once. If unknown correction signs reverse independently at the two sites, their allowed differential impact survives. A gain derivative known only at the pivot needs an independent curvature price before assigning a finite response. For example $|K'_Z|\le C$ along a held path gives a tangent error at most $C|\Delta Z|^2/2$. For smooth log levels and observed time-windowing charge the actual gate operation before converting endpoints. A common null with zero charge, zero source or a saturated reader cannot test the profile.

A matched **electronic** pair remains a separate control. [Lange et al., Eq. 2 and Yb optical comparison, p. 4](https://arxiv.org/pdf/2010.06620#page=4) adopt the E3/E2 local alpha slope −6.95 for their orientation. This is a differential atomic electronic gain in alpha and not a calibrated nuclear charge. A common electron-scale multiplier of the two ideal optical frequencies cancels. An ideal matched optical ratio can provide a nuisance control for alpha only with its own sensitivity, gate overlap, epoch and transfer in hand. Cs, a free-running Rb link and that direct Yb observable do not share an identical electron or nuclear kernel by definition.

**Recommendation for held work.** Obtain a separately validated kinetic-energy *difference* with electronic, magnetic, nuclear and reference costs over a specified excursion. Hold the electronic control and covariance, compare a second species against that same transfer and freeze a corrected matched path with a known nonzero source contrast. Only a joint residual disjoint from the priced support rejects that transfer. Retain the measured Sr frequency and budget as operating evidence, and KRb as a distinct sensitivity case where an external potential calculation supplies orientation. **No go for a signed Sr gain from Table I. Conditional pass for the square-root calibration example and for an independently modeled sensitive rival. Neither experiment assigns a signed gain in STO by itself.** Keep historical reviews and owner decisions unchanged.
