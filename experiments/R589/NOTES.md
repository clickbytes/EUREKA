# R589 · Four material readouts can collapse to one direction

E-545 · [Plan](PLAN.md) · [Run record](RUN-001.md) · [Joint control](check.py) · [Transcript](results.txt) · [Challenge A](review-A.md) · [Challenge B](review-B.md)

## Decisions B1 through B5

The conditional log slope is local to one calibrated lab state. [D6-01](D6-01.md) reads a ratio and supplies no independent material derivative at that state. [D5-01](D5-01.md) has a second composition unless nuclear binding and neutron contrast have been priced. [D5-02](D5-02.md) inverts a line under specified point-Coulomb dynamics. [D9-01](D9-01.md) counts occupied sites per volume. [D9-02](D9-02.md) introduces an independently adjustable directional elastic modulus. All retain their signed status and held lists from the [fixed input](PLAN.md). STO docs/theory.md S2 uses conditional material weighting. The clock mechanics and elasticity are external. The atomistic claims add no expansion law. These are comparisons of published summaries, without simulated trajectories.

## A conditional elimination

Use one colocated lab, the same epoch pair, positive levels, SI readers reduced to dimensionless ratios, $\hbar=c=1$ in the algebra. Take $X=v/\Lambda$, $Y=M/\Lambda$, fixed $\alpha$ and electron Yukawa. Denote changes by $\delta$. First hold phase, density protocol, isotope, shape and dimensionless stiffness fixed. Assume $m_{\rm at}\propto m_p$ and identical fractional response of all nuclei. For $r_i=m_e/(m_e+m_i)$,

| Row | First-order log change |
|---|---|
| $r=m_e/m_p$ | $u=(1-f_p)\delta\ln X$ |
| H and D frequency ratio D/H | $(r_p-r_d)u$ |
| Hydrogen length in electronic rods $a_H m_e$ | $r_p u$ |
| Electronic density units $\rho/m_e^4$ | $-u$ |
| $c_s/c$ | $u/2$ |

Every displayed reader is then collinear. At constant $\alpha$ the product of a hydrogen frequency and its own radius in light units is constant. A radius calculated with the same spectral inputs offers a calibration check only. The isotope contrast becomes insensitive when equal masses eliminate differential recoil. In their regular positive domains the electronic density and sound rows still respond there if u is nonzero. The shared null $2\delta\ln(c_s/c)+\delta\ln(\rho/m_e^4)=0$ holds for any platform with constant $C/m_e^4$, including ordinary elasticity at fixed scales.

## Exact rival and influence of a premise

Remove the assumption about shape. Write $n=Z_c a_0^3/V_c$, $a_0=1/(\alpha m_e)$, $C=b\,\alpha^5m_e^4$ with b the directional stiffness in electronic pressure units and $m_{\rm at}=B m_p$ at constant B. At fixed $\alpha$ the two electronic ratios are

$$D=\rho/m_e^4=B\alpha^3 n/r,\qquad V=c_s/c=\alpha\sqrt{br/(Bn)}.$$

Thus a material change $\delta\ln n$ can exactly mimic the opposite of a change in r at fixed b. Indeed $r\to j r$, $n\to j n$ with any $j>0$ preserves both readings. At fixed density a fourfold stiffness change doubles the speed while leaving the proton fraction unchanged. The product $D V^2=\alpha^5 b$ independently of r. At variable $\alpha$ the change is $5\delta\ln\alpha+\delta\ln b$. Zero stiffness loses the logarithm and the propagating branch. Negative stiffness marks an unstable branch. A same-direction time of flight measures a packet speed. Comparing to a static C also needs an adiabatic or isothermal conversion and limited dispersion. [Exact controls](check.py) verify cancellation and the extra nuisance column.

## Gravity supplies a second direction only with a real observation

Use r in the first table row as the reference for the four derived readings. At a fixed ideal white-dwarf reference define the coefficient $C_*$ as in [R588](../R588/D7-01.md). With $N_*=M_*/m_p$ and the isotope derivative $k=(r_p-r_d)(1-f_p)$, the natural log first-order system at fixed structure is

$$
\binom{\delta\ln R_{\rm DH}}{\delta\ln N_*}=
\begin{pmatrix} k&0\\-3f_p&3\end{pmatrix}
\binom{\delta\ln X}{\delta\ln Y}.
$$

At k zero the first row vanishes. For small nonzero k the inversion is ill-conditioned. Both epochs need independent proton-unit calibration of the stellar count at matched composition. The combination $k\delta\ln N_*+3f_p\,\delta\ln R_{\rm DH}$ returns $3k\delta\ln Y$ under the matching contract. Allow composition or gravity normalization to change and the right side acquires $k\delta\ln(C_*/\mu_e^2)$ even for the ideal nucleon count. Removing the second observation leaves the exact direction $(0,1)$ free. Removing the prescribed proton response gives a free x calibration. Derivatives of a law in a hypothetical parameter family differ from time derivatives along a star.

The hydrogen spectrum, silicon sphere, radio absorber, burst and Sirius orbit use different locations, supports and calibrations. Their quoted errors cannot be stacked to estimate $\delta\ln Y$. For a matched data vector with joint covariance C and fixed weights w, use $w^T C w$. A change of k or $f_p$ as part of calibration requires nuisance columns. An ordinary fixed-scale account also satisfies the same local null. The material identity is conditional. A calibration-free material-to-star test remains open. See [the acoustic follow-up](../R590/NOTES.md).
