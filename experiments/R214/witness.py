from fractions import Fraction as Q

# Piece actions (A,B,C) in J s. The stipulated calibration is C=A+B;
# the four observed column gains are exactly one.
def common(exclusive, shared):
    # Three exclusive pieces followed by one common piece.
    return [tuple(map(Q, row)) for row in exclusive + [shared]]

def pair(exclusive, overlaps):
    # Exclusive E1,E2,E3 then I12,I13,I23.
    return [tuple(map(Q, row)) for row in exclusive + overlaps]

def ratio(rows, indices):
    aa = sum(rows[i][0] for i in indices)
    bb = sum(rows[i][1] for i in indices)
    cc = sum(rows[i][2] for i in indices)
    return aa, bb, cc, bb / aa

# Four-piece common-part witnesses. Each window is E_i + I, union is all.
# Index 3 is I. All pieces and all channel actions are strictly positive.
common_one = common([[1, 1, 2]] * 3, [1, 1, 2])
common_two = common([[Q(1, 4), Q(9, 8), Q(11, 8)]] * 3,
                    [1, Q(1, 8), Q(9, 8)])
common_five_two = common([[Q(1, 18), Q(67, 72), Q(71, 72)]] * 3,
                         [1, Q(1, 8), Q(9, 8)])

for rows, target in [(common_one, Q(1)), (common_two, Q(2)),
                     (common_five_two, Q(5, 2))]:
    for i in range(3):
        _, _, _, x = ratio(rows, [i, 3])
        assert x == 1
    assert ratio(rows, [0, 1, 2, 3])[3] == target
    assert all(a > 0 and b > 0 and c == a + b for a, b, c in rows)

# Six-piece pair-only witness at u=1: each piece has equal positive A and B.
pair_one = pair([[1, 1, 2]] * 3, [[1, 1, 2]] * 3)
for i, inds in enumerate(([0, 3, 4], [1, 3, 5], [2, 4, 5])):
    assert ratio(pair_one, inds)[3] == 1
assert ratio(pair_one, list(range(6)))[3] == 1
assert all(a > 0 and b > 0 and c == a + b for a, b, c in pair_one)

# Reciprocal common-arm witnesses follow by swapping A and B on each piece.
def reciprocal(rows):
    return [(b, a, a + b) for a, b, _ in rows]
for rows, target in [(common_two, Q(1, 2)),
                     (common_five_two, Q(2, 5))]:
    rev = reciprocal(rows)
    assert all(ratio(rev, [i, 3])[3] == 1 for i in range(3))
    assert ratio(rev, [0, 1, 2, 3])[3] == target
    assert all(a > 0 and b > 0 and c == a + b for a, b, c in rev)

# All equalities are rational and exact.
print('PASS R214 F03 exact common witnesses u=1,2,5/2 and reciprocal controls')
print('PASS R214 F03 exact pair-only witness u=1')
