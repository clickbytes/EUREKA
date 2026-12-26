# Independent challenge · signed reader and price of an ambiguity

[Protocol](PLAN.md) item 3 · [reader under review](D9-04.md). Clock77 wrote D1-01 and had read Westphal's apparatus supplement. I did not write the reader witness. This is a separate internal challenge of the mechanics, harmonic support and interpretation. No drive fit, external review, new observations or owner acceptance.

## Sign and paper check

Using a positive-frequency component multiplied by $e^{-i\omega t}$ converts a velocity term to $-i\omega$ and a physical delay to $+i\omega\delta$ in the exponent. The signed stiffness is $m(\omega_0^2-\omega^2)-ib\omega/l^2$. The loss sign is consistent with mean input power $b\omega^2|x|^2/(2l^2)>0$ for nonzero steady motion and damping. This is an independent passivity test. At resonance an applied cosine gives a positive sine displacement. Above resonance applying a positive modulus alone instead of the signed complex reader leaves the in-phase part negative. With the frequency held fixed, the quality sensitivity of the log magnitude is negative, approaching −1 at resonance.

I retrieved the [versioned primary PDF](https://arxiv.org/pdf/2009.09546v2) and compared its SHA-256 with the [existing extraction](../R593/D2-05.md). The same PDF gives the linear susceptibility in Eq. 1 on p. 10. The printed product in Eq. 2 and the square root in Eq. 3 on p. 11 fail the reciprocal and dimensions checks respectively. With a causal Laplace derivative s, one requires $\chi=1/[m(s^2+\gamma s+\omega_0^2)]$ and chooses $s=-i\omega$ under this time convention. The paper instead writes $s=+i\omega$ on the imaginary axis. Changing convention must conjugate every signed transfer at once. The reconstructed damped poles and prefactor in the note are consistent. An implementation cannot be inferred merely from the typesetting.

I rechecked Supplement p. 8 for small-amplitude resonance, p. 10 Fig. 6 and Eq. 1, p. 11 for prewarping and compensation, pp. 13–14 for voltage-to-video timing and p. 18 Table II. The measured $509\pm3$ ms lag is included in source tracking. It is not a new independent bound on force-transfer error. Approximate zero-phase processing in an offline chain does not replace signed inversion. At 250 samples/s a nominal 132 Hz analog knee would exceed the 125 Hz Nyquist frequency. The printed knee alone gives no deterministic stop-band bound. At 286 samples/s the Nyquist frequency is 143 Hz. No specific alias amplitude follows from either number.

## Exact challenge to the filter witness

Put $u=\omega T/4$. The proposed residual is
$$R=1-\epsilon/4+(3\epsilon/8)\cos u-(\epsilon/4)\cos2u+(\epsilon/8)\cos3u.$$
Its individual taps at zero and paired shifts in steps of $T/4$ are $1-\epsilon/4$, $3\epsilon/16$, $-\epsilon/8$, $\epsilon/16$. They sum to one including both signs of each shift. Nonnegative gain in Fourier space coexists with **negative time weights** at the two half-turn taps. The sum of absolute weights is $1+\epsilon/2$. For a strictly periodic signal the two half-turn taps coincide, as do appropriate first and third taps. The four folded weights are $(1-\epsilon/4,\epsilon/4,-\epsilon/4,\epsilon/4)$, again with absolute sum $1+\epsilon/2$. Arbitrary bounded errors on input readings can therefore enlarge after filtering even when every spectral gain is at most one. A convex-bin argument after filtering must start with an error bound on those filtered readings, or use the signed operator norm. A common delay T, rather than a generic large delay, makes both readers causal while retaining the original phase on all integer harmonics. No identification of this kernel with the published filters is warranted.

Multiplying $\Pi$ by its own quarter-cycle shift gives $-\Pi$. Its range consists of the modes indexed by 2 modulo 4. At $\phi=\pi$ the ordered quartet is $(F_3,F_4,F_5,F_4)$, giving $W/4$. At $\pi/2$ it is $(F_4,F_3,F_4,F_5)$ giving $-W/4$. The far point has the same correction as the near. This verifies span conservation and the exact reduction in curvature even for nonsinusoidal force. A gain bound at the second harmonic alone would leave the sixth and higher members of the same residue class free. The first omitted sixth harmonic is just beyond the nominal band, and the band edge alone cannot bound the resulting tail.

## Arithmetic and cost

Substitution of the listed SI values in the damped equation gives $9.35177697\times10^{-8}$ N/m and the following two complex numbers in µN/m.
$$D_1=-1.07682395-0.06751610i,\qquad D_2=-4.58784910-0.13503220i.$$
Principal angles are −176.4123° and −178.3141°. The corresponding nm amplitudes per fN are 0.926837 and 0.217873. The first-line static fraction is 0.0866757. The voltage lag corresponds to 2.327148° and 3 ms to 0.013716°. Multiplying the latter in radians by five gives 0.0011969468. Nominal instrument numbers suffice for these arithmetic checks only.

At $p=0$, the law values share denominator 3600 with numerators 400, 225, 144. Thus $J_0=94/256=47/128$. For $p=1$ cancel $e^{-5}$ from all three entries and use $(4e^2/9,5e/16,6/25)$. This gives $J_1=0.599567621924$, $1-J_0/J_1=0.38757950467$ and $40(J_1-J_0)/4=2.32380121924$ fN. An independent way to see the last amount for a fixed span is that the equal endpoint shifts $-d$ and middle shift $+d$ change W by $-4d$. The absolute sum of the signed residual weights is four for $|J|\le1$, so no smaller uniform per-level change suffices for that fixed contrast. This is a statement about one exact design alignment. In a joint test both laws have their own error budgets.

## Decision

No algebraic obstruction to the conditional ambiguity. The earlier failed whole-period delay alternative stays withdrawn on infinite stationary measurements. If an actuator certifies the signed higher harmonics and all off-line tails tightly enough to violate the design requirement, the presented residual can be rejected without selecting a range. A signed estimate for one fitted amplitude cannot by itself do this. The measured apparatus imposes further constraints. No experimental rejection of gravity or of a theory follows.
