from fractions import Fraction as Q

for a, b, expected in [(0, 1, Q(1, 2)), (Q(1, 2), Q(1, 2), Q(1, 4))]:
    mean = (a+b)/2
    assert mean == Q(1, 2)
    assert Q(a*a+b*b, 2) == expected
    assert expected == mean**2 + Q((a-b)**2, 4)
print("PASS equal records, second moments 1/2 and 1/4")
