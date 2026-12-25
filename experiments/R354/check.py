from math import sqrt

# Energies in initial rest energy units, momentum in Mc.
for beta in (0, .9, .99, .999, .99999):
    gamma = 1 / sqrt((1-beta)*(1+beta))
    p = gamma * beta
    for h in (0, 1):
        final = sqrt(p*p + (1+h)**2)
        q = h*(2+h)/(final+gamma)
        assert abs(1+2*gamma*q+q*q-(1+h)**2) < 1e-14
        assert abs(final-gamma-q) < 1e-12
        assert abs(p/final-beta/(1+q/gamma)) < 1e-14
        print(beta, h, gamma*h, q, p/final)
