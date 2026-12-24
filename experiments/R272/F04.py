"""R272/F04: independence inside the group that M1 holds.

D entry: follows from other members of the group (parents listed; domain and definition entries
held by M1 may appear). I entry: a variant of M1 breaks this entry and keeps every other member.
U: neither is shown. An I claim with a derivation from members of the group is rejected.
"""
import itertools
import sys
from pathlib import Path

import sympy as sp

CYCLES = (12, 5)
sys.path.insert(0, str(Path(__file__).resolve().parent))
from models import held
from subs import P, USED, GRAPH

G = held("M1")

# entry -> (parents, argument)
DEP = {k: (GRAPH[k], "F01 graph") for k in "BOO ONE WAV KRE QKE EJO XCL NOS FSL CON EAF GRP TRA ROT".split()}
DEP.update({
    "REL": ("ONE BOO", "all processes share the same boosts"),
    "ISO": ("BOO FIN", "boosts in two directions compose to a rotation when K > 0"),
    "HOM": ("ACT CON", "inverse Noether theorem, imported"),
    "CTX": ("BOO", "the boost formula is continuous in the event"),
    "CTV": ("BOO", "the boost formula is continuous in the velocity"),
    "FIN": ("FSL LGT", "light's finite speed on the shared cone is an invariant speed"),
    "MET": ("ONE RAT", "an invariant metric is a constant times eta; constant rest energies fix the factor"),
    "BLK": ("MET", "special case"),
    "MES": ("REV", "a reversible map of a finite set is a bijection"),
    "REV": ("MES", "a finite unitary has an antiunitary reversal"),
    "TRV": ("NRM TRA", "a translation-invariant isometry with finitely many components is unitary"),
})

# entry -> (variant of M1 that breaks it, why the other members survive). Each was gone through by hand.
# "bound" means the sentence names no "every", "no" or "all" and so speaks of its own case only.
IND = {
 "DIM": ("M1 in 4+1 dimensions",
   "free Maxwell stays scale free; a massive Dirac particle keeps two states (XCL); line waves, fields and finite systems do not use the number"),
 "ACT": ("a label of fluid elements with u.d(chi) = -chi/tau, no further variable allowed",
   "local, causal, frame independent; adds no energy, particle or light; finite motion and other actions are bound to their systems"),
 "BND": ("add a decoupled free massive field of negative energy and positive norm",
   "it is a quantum of its own local field (CRE, LBC), carries no long-range force, and EJO, CPS speak of other systems"),
 "PSN": ("add a decoupled free massive field of negative norm and positive energy",
   "no coupling, so finite-system probabilities (NOS, SVO) and every other sector are unchanged"),
 "ALP": ("add two massive fields sigma, chi with potential (1 + sigma^2) chi^4",
   "rest masses stay constant (MET, RAT), energy positive, no long-range force, light untouched"),
 "VEF": ("light is a free massless scalar",
   "it is massless, on the cone, scale free, with oscillator modes; it couples to nothing; IDN speaks of vector fields only"),
 "ALU": ("allow only the unitaries that commute with a fixed observable",
   "CPS holds with fewer operations; MES, REV speak of the motion, not of operations"),
 "CPS": ("the thermal system is in an inverted Gibbs state",
   "equal energies still have equal weight (EQW); the spectrum is finite (BND); no other entry names the state"),
 "EQW": ("unequal weights on a degenerate ground space",
   "a ground-space state gives no work from any number of copies (CPS); nothing else names the weights"),
 "LFC": ("two free species of unequal mass mixed in one field of definite charge (R261 F03)",
   "positive norm and energy, charge conserved, every particle created by a field (CRE); the Hermitian fields stay local (LBC)"),
 "CRE": ("add a free particle species that no field creates (R261 F05)",
   "relativistic, positive, with a conserved charge and a first-derivative action; fields of the other species unchanged (LFC)"),
 "IDN": ("add a massive vector with a coupling g phi^2 A^2, g > 0, to a neutral scalar",
   "positive energy, massive so no long-range force; MCP speaks of charge, which neither field carries"),
 "MCP": ("add -(g/4)|phi|^2 F^2 to the Higgs sector, F its own massive vector",
   "gauge identity kept (IDN), energy positive, vector stays massive (ONF); light and the FR33 field untouched"),
 "ONF": ("add a second massless vector coupled minimally to a new charged field",
   "gauge identity and minimal coupling hold; charges are steps of q; SHR is bound to the FR39 medium"),
 "CHS": ("add a charged field of charge sqrt(2) q to the Higgs sector",
   "same minimal coupling and gauge identity; charge conserved; no other entry compares charges"),
 "GDC": ("the FR31 family is H(s) = s sigma_z, degenerate at s = 0 only",
   "a finite quantum system; all sentences on finite systems hold for it; no other entry counts ground states"),
 "CSY": ("the FR39 field is a real double-well field",
   "exact discrete symmetry (SYM), local forces (SHR), inertia (INR); the FR33 phase field is another sector"),
 "SYM": ("the FR39 potential gets a small linear breaking term",
   "CSY holds only if an explicitly broken symmetry still counts as broken, a loose reading; local forces and inertia unchanged"),
 "SGV": ("the FR33 field is identified with its negative",
   "gauge coupling, current and phase sentences are local and unchanged (ONZ, NBO)"),
 "DFS": ("the FR35 solid has different stiffness in tension and compression",
   "stress depends on first gradients (FGR); convex positive energy; speeds bounded and below c"),
 "CAU": ("the FR37 material takes the advanced response",
   "a choice of solution, not of law; every law and symmetry of the material is unchanged"),
 "NOO": ("keep the zero-point term of a mode",
   "H = omega(N + 1/2) keeps energy = constant times generator and action times frequency; lowest energy exists"),
 "BOR": ("position statistics |psi|^2 smeared by a fixed Gaussian; SHW read as: one wave fixes both",
   "momentum statistics unchanged (KRE); spreads only grow (QKE); finite systems do not use BOR"),
 "CND": ("transfer model for joint tables (R235 F04), finite systems with at most two measured parts",
   "nonnegative, no signalling (NOS), certain outcome kept (CRT); motion and states unchanged"),
 "CRT": ("every outcome of an m-outcome measurement has probability 1/m",
   "no signalling and the joint rule hold for any number of parts; motion and states unchanged"),
 "PIN": ("give a pair of independent coins the shared cause lambda with b = lambda + x (mod 2)",
   "observed statistics do not change at all; only the described causes do; argued, and weak"),
 "POS": ("describe a product pair by shared causes with signed weights (R240 F01)",
   "observed statistics do not change at all; argued, and weak"),
 "RVS": ("the FR38 system has three levels and a complex cycle A12 A23 A31",
   "a real Hamiltonian is not needed for REV or MES; the reversal is antiunitary and ignores only the chosen variables"),
}
# claimed before review.md and withdrawn
WITHDRAWN = {"SPE": "the body couples to nothing and makes no excitation, so M1 does not hold the entry",
             "SHW": "the variant's mean momentum changes in time, so it breaks CON",
             "CHG": "other charges stay conserved, so the sentence stays true",
             "RAT": "a mass that follows sigma leaves the metric eta, so MET breaks",
             "OSP": "two degenerate modes exist already; nothing breaks",
             "CLN": "a Majorana mass needs anticommuting fields for an action, and then NDF is not shown"}

UNRESOLVED = sorted(G - set(DEP) - set(IND))


def check_claims(dep, ind):
    assert not set(dep) & set(ind)
    assert set(dep) <= G and set(ind) <= G
    for k, (parents, why) in dep.items():
        assert why
        for p in parents.split():
            assert p in USED, p
            assert p in G or P[p]["class"] in ("domain", "definition"), (k, p)
    for k in ind:
        if k in dep or (k in GRAPH and all(p in G or P[p]["class"] in ("domain", "definition")
                                           for p in GRAPH[k].split())):
            raise ValueError("independence claimed for a derived entry: " + k)


def commutators():
    K = sp.symbols("K", positive=True)

    def boost(i):  # generator acting on (t, x, y, z)
        M = sp.zeros(4)
        M[0, i], M[i, 0] = -K, -1
        return M

    Kx, Ky = boost(1), boost(2)
    C = Kx * Ky - Ky * Kx
    Jz = sp.zeros(4)
    Jz[1, 2], Jz[2, 1] = -1, 1
    assert C == -K * Jz or C == K * Jz
    assert C.subs(K, 0) == sp.zeros(4)  # at K = 0 the argument fails


def rvs_witness():
    """H nondegenerate and diagonal: a reversal is phases times conjugation. It multiplies the cycle
    A12 A23 A31 by conjugation, so A -> +-A needs the cycle real or imaginary."""
    cycle = sp.exp(sp.I * sp.pi / 4)
    for sign in (1, -1):
        assert sp.simplify(sp.conjugate(cycle) - sign**3 * cycle) != 0


def wave_witnesses():
    s, b, d = sp.symbols("s b d", positive=True)
    x = sp.symbols("x", real=True)
    psi = (2 * sp.pi * s**2)**sp.Rational(-1, 4) * sp.exp(-x**2 / (4 * s**2))
    chi = sp.exp(sp.I * b * x**2) * psi
    dk2 = sp.integrate(sp.simplify(sp.conjugate(sp.diff(chi, x)) * sp.diff(chi, x)), (x, -sp.oo, sp.oo))
    assert sp.simplify(dk2 - (1 / (4 * s**2) + 4 * b**2 * s**2)) == 0
    assert sp.expand(s**2 * dk2 - sp.Rational(1, 4) - 4 * b**2 * s**4) == 0  # bound kept, another wave
    assert sp.expand((s**2 + d**2) / (4 * s**2) - sp.Rational(1, 4) - d**2 / (4 * s**2)) == 0


def action_witness():
    """A first-order autonomous Lagrangian a(q) q' - V(q) gives no first-order motion."""
    t = sp.symbols("t")
    q = sp.Function("q")(t)
    Q = sp.symbols("Q")
    a, V = sp.Function("a"), sp.Function("V")
    L = a(q) * q.diff(t) - V(q)
    from sympy.calculus.euler import euler_equations
    eq = euler_equations(L, q, t)[0].lhs
    assert not sp.simplify(eq).has(sp.Derivative(q, t))


def finite_reversal():
    """Every permutation of up to 5 states is reversed by some permutation; a merging map by none."""
    for n in range(2, 6):
        perms = list(itertools.permutations(range(n)))
        for T in perms:
            inv = tuple(T.index(i) for i in range(n))
            assert any(all(th[T[th.index(i)]] == inv[i] for i in range(n)) for th in perms)
    reset = (0, 0)
    assert len(set(reset)) < 2


def spectrum_witness():
    k, m = sp.symbols("k m", positive=True)
    assert sp.limit((sp.sqrt(k**2 + m**2) - m) / k, k, 0) == 0


def reach(a):
    out, todo = set(), [a]
    while todo:
        for p in DEP[todo.pop()][0].split():
            if p in DEP and p not in out:
                out.add(p)
                todo.append(p)
    return out


def cycles():
    cyc = sorted(k for k in DEP if k in reach(k))

    def free(nodes):
        done = set()
        while True:
            ready = [k for k in nodes if k not in done
                     and all(p in done for p in DEP[k][0].split() if p in nodes)]
            if not ready:
                return len(done) == len(nodes)
            done.update(ready)
    for r in range(len(cyc) + 1):
        cut = next((c for c in itertools.combinations(cyc, r) if free(set(DEP) - set(c))), None)
        if cut is not None:
            break
    assert (len(cyc), len(cut)) == CYCLES, (cyc, cut)
    print("on a cycle", len(cyc), " ".join(cyc))
    print("removable together at most", len(DEP) - len(cut), "of", len(DEP), "; a smallest cut:", " ".join(cut))


def momentum_witness():
    """The withdrawn SHW variant: a free packet with exp(i b x^2) has mean momentum growing in time."""
    t, x0, v, b, m = sp.symbols("t x0 v b m", real=True)
    mean_p = m * v + 2 * b * (x0 + v * t)
    assert sp.diff(mean_p, t) == 2 * b * v


def main():
    check_claims(DEP, IND)
    assert all(len(v) == 2 and all(v) for v in IND.values())
    assert set(WITHDRAWN) - {"SPE"} <= set(UNRESOLVED) and "SPE" not in G
    cycles()
    momentum_witness()
    # negative controls: false independence claims must be caught
    for bad in ("GRP", "MES", "ISO", "WAV"):
        try:
            check_claims({k: v for k, v in DEP.items() if k != bad}, {**IND, bad: "false claim"})
        except ValueError:
            continue
        if bad in GRAPH:
            raise AssertionError("false independence claim not caught: " + bad)
        assert bad in DEP  # listed only in DEP: the first assert of check_claims guards it
        try:
            check_claims(DEP, {**IND, bad: "false claim"})
        except AssertionError:
            continue
        raise AssertionError("false independence claim not caught: " + bad)
    commutators()
    rvs_witness()
    wave_witnesses()
    action_witness()
    finite_reversal()
    spectrum_witness()
    assert (len(G), len(DEP), len(IND), len(UNRESOLVED)) == (84, 25, 28, 31), (len(G), len(DEP), len(IND), len(UNRESOLVED))
    print("dependent", len(DEP), " ".join(sorted(DEP)))
    print("independent", len(IND), " ".join(sorted(IND)))
    print("unresolved", len(UNRESOLVED), " ".join(UNRESOLVED))
    print("PASS F04")


if __name__ == "__main__":
    main()
