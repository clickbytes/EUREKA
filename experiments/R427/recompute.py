"""R427 F02. Recompute the numbers changed in the corrected STO tree from its own programs.

usage: PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 recompute.py <path to STO tree>
Columns: what, printed, computed. External inputs typed here are marked [input].
"""
import sys

# this file was first called numbers.py, which would shadow the standard module that mpmath imports
if sys.path and __file__.startswith(sys.path[0]):
    del sys.path[0]
sys.modules.pop("numbers", None)
import math

sys.dont_write_bytecode = True
sys.path.insert(0, sys.argv[1] + "/proofs")
import core_numbers as cn  # noqa: E402
import quadratic_field as qf  # noqa: E402


def row(what, printed, computed):
    print("%-58s | %-22s | %s" % (what, printed, computed))


g = lambda x: "%.3g" % x
n5 = cn.drift_bound()
h = cn.n7_h_rec()
row("N5 drift bound /yr", "1.04e-16", g(n5))
row("N5 potential row (old input, not changed)", "1.0e-6", g(cn.n5_epochs()[1][2]))
row("N5 potential row, same method as drift [input values]", "-", g((7e-8 + 9e-7) / 0.954))
row("N5 quasar / CMB", "5.3e-6 / 1.9e-2", g(cn.n5_epochs()[3][2]) + " / " + g(cn.n5_epochs()[4][2]))
for dphi, pc in ((1.0, "3.3e-8"), (0.1, "3.3e-10")):
    gs, c = cn.n4_tuning(0.02, dphi)
    row("N4 |d_g*| and cancellation, dphi=%g" % dphi, ("8.7e-11 ; " if dphi == 1 else "- ; ") + pc, g(gs) + " ; " + g(c))
row("N6 repeat time to reach N5, yr", "2.4", g(cn.n6_drift_bound(cn.n6_ratio_precision(), 1.0) / n5))
floor = cn.n6_alpha_floor()
row("N6 alpha floor /yr ; N5/floor", "2.2e-18 ; 47", g(floor) + " ; " + g(n5 / floor))
K = abs(cn.TH_KQ)
for sem, months, pb, pr in ((1.4e-13, 4, "2.4e-16", "2.3"), (1.4e-13 * 220 / 280, 7, "1.1e-16", "about 1.1")):
    b = 2 * math.sqrt(12) * sem / (months / 12) / K      # linear trend vs mean, uniform sampling [input SEM]
    row("N6 trend bound, %d months ; /N5" % months, pb + " ; " + pr, g(b) + " ; " + g(b / n5))
row("N6 by-eye fit 3.3e-16 [input] / N5", "3.2", g(3.3e-16 / n5))
for old in (8, 15):
    row("N6 span, months (old %d, sigma ~ T^-1.5)" % old, "7 and 13", g(old * (8.4e-17 / n5) ** (2 / 3)))
row("N6 new alpha limit 2 sigma ; old/new", "6.8e-19 ; about 5", g(1.8e-19 + 5e-19) + " ; " + g(3.2e-18 / 6.8e-19))
row("N7 m=H_rec", "2.3e-6", g(cn.n7_max_shift(n5, h)))
row("N7 starts later (drift/(H0 sqrt Om))", "2.7e-6", g(n5 / (cn.H0_PER_YEAR * math.sqrt(cn.OMEGA_M))))
age = cn._age(0.0)
row("N7 still rolling (drift x age)", "1.4e-6", g(n5 * age))
row("N8 p needed for 1e-2", "1.26", g(cn.n8_required_decay_index(1e-2, n5)))
row("N8 attractor beta=1", "3.0e-4", g(cn.n8_max_shift(n5, 0.75, 0.75 * math.sqrt(8 / 3 - 1) * cn.H0_PER_YEAR)))
lo, hi = cn.n9_lifetime_window()
row("N9 lifetime window, yr", "3.7e5 to 8.2e8", g(lo) + " to " + g(hi))
row("N9 largest at z 2..4.2", "1.4e-6", g(cn.n9_amplitude_at(2.0)) + " (z=2), " + g(cn.n9_amplitude_at(4.2)) + " (z=4.2)")
d = cn.n10_min_coupling()
row("N10 d_min ; in DD unit", "0.026 ; 0.037", g(d) + " ; " + g(d * math.sqrt(2)))
row("N10/N4 cancellation", "2e-8", g(cn.n4_tuning(1e-2, 1e-2 / d)[1]))
row("N11 decades short (m=H_rec ; m=0.1/yr)", "97 to 111", g(cn.n11_shortfall_decades(h)) + " ; " + g(cn.n11_shortfall_decades(0.1)))
w = {x: qf.window(x) for x in (1.0, 1.5, 2.0, 3.0)}
for x, p in ((1.0, "3.2e-30 to 3.4e-29"), (1.5, "7.4e-30 to 5.1e-29"), (3.0, "3.1e-29 to 1.0e-28")):
    row("N12 window xi=%g, eV" % x, p, g(w[x][0]) + " to " + g(w[x][1]))
dec = lambda x: math.log10(w[x][1] / w[x][0])
row("N12 factor at xi=1.5", "6.9", g(w[1.5][1] / w[1.5][0]))
row("N12 decades xi=1.5 ; 1 ; union", "0.84 ; 1.02 ; 1.5", "%s ; %s ; %s" % (g(dec(1.5)), g(dec(1.0)), g(math.log10(w[3.0][1] / w[1.0][0]))))
lim = max(x / 100 for x in range(700, 1001) if qf.window(x / 100) is not None)
row("N12 largest xi with a window", "about 8.5; none >= 8.6", g(lim))
row("N12 top shift x xi at xi=8", "0.085", g(8 * qf.max_shift_at_upper_edge(8.0)))
row("N12 top shift xi=1.5", "0.057", g(qf.max_shift_at_upper_edge(1.5)))
z = qf.onset_redshift(w[1.5][1] * (1 - 1e-9), 1.5)
row("N12 drift/bound at upper edge, xi=1.5", "0.18", g(qf.m_per_year(w[1.5][1]) * 1e-2 / (1 + z) ** 3 / qf.drift_bound()))
for x in (1.0, 1.5, 2.0, 3.0):
    row("N12 quasar margin at lower edge, xi=%g" % x, "128 (xi=1.5); >= about 50",
        g(qf.quasar_bound() / qf.quasar_amplitude(w[x][0], x, 1e-2)))
c = qf.min_coupling(1e-2, 1.5)
row("N12 C_min ; phi_ini/M_Pl", "0.25 ; 0.28", g(c) + " ; " + g(qf.phi_ini_over_mpl(1e-2, c)))
row("A9 strange quark factor ; weakening", "0.91-0.89 ; 5-7 %",
    "%s-%s ; %s-%s %%" % (g(1 - .093), g(1 - .109), g(100 * (.952 / .907 - 1)), g(100 * (.952 / .891 - 1))))
row("alpha/v 1.9e-3 -> per v/Lambda [input 3 heavy quarks]", "2.4e-3", g(1.9e-3 / (1 - 3 * 2 / 27)))
row("bridges: CMB/quasar", "> 3000", g(cn.n5_epochs()[4][2] / cn.n5_epochs()[3][2]))
row("H8 Lambda_res bound (not changed)", "0.42 %", "not recomputed (selfconsistency.py unchanged in value)")
