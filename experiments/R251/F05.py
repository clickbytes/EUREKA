"""R251 F05: Pauling value, quoted measurement, frozen two-level units."""
from mpmath import mp, mpf, log, exp

mp.dps = 30
R = mpf("8.31446261815324") / mpf("4.184")     # cal/(K mol)
pauling = R * log(mpf(3) / 2)
assert mpf("0.805") < pauling < mpf("0.807")
obs, err = mpf("0.82"), mpf("0.05")
assert abs(obs - pauling) / err < mpf("0.3")
assert obs / err > 16                           # control: zero is excluded

assert mpf(3) / 2 * log(mpf(4) / 3) > log(mpf(3) / 2) > 0
assert mpf(3) / 2 * log(mpf(4) / 3) > log(2) / 2   # consistent with the F02 bound


def h(p):
    return -p * log(p) - (1 - p) * log(1 - p)


p_f = 1 / (1 + exp(1))                          # frozen at kT_f = gap
assert h(p_f) > mpf("0.5")
assert h(1 / (1 + exp(200))) < mpf("1e-80")     # equilibrium value goes to 0
# two gaps, one freezing temperature: frozen entropies differ
assert h(1 / (1 + exp(1))) - h(1 / (1 + exp(2))) > mpf("0.1")
print("ok F05")
