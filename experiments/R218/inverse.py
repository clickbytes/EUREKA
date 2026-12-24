"""Exact vector and positive composition compatibility in R218/F04."""

from fractions import Fraction


ZERO = (Fraction(0),) * 3


def scale(vector, scalar):
    return tuple(value*scalar for value in vector)


def dot(left, right):
    return sum(a*b for a, b in zip(left, right))


def shape(row, z):
    return row[0] + row[1]*z


def identify(rows, charges, odd, field_known_nonzero=False):
    """Return (z or None, y_reference or None, index or None).

    None in z means any positive z. An absent reference means either zero
    field (if a charge is nonzero) or arbitrary field (all-neutral).
    """
    assert len(rows) == len(charges) == len(odd) and rows
    if any(a < 0 or b < 0 or a+b <= 0 for a,b in rows):
        raise ValueError("Invalid response row")
    charged = []
    for i, (q,d) in enumerate(zip(charges, odd)):
        if q == 0:
            if d != ZERO:
                raise ValueError("Neutral odd signal")
        else:
            charged.append(i)
    if not charged:
        return None, None, None
    vectors = {i: scale(odd[i], 1/charges[i]) for i in charged}
    if all(y == ZERO for y in vectors.values()):
        if field_known_nonzero:
            raise ValueError("Independent nonzero field contradicts zero charged odd signals")
        return None, None, None
    j = next(i for i in charged if vectors[i] != ZERO)
    reference = vectors[j]
    z = None
    for i, y in vectors.items():
        projection = dot(y, reference)
        if projection <= 0:
            raise ValueError("Mixed zero signal or opposite orientation")
        rho = dot(reference, reference)/projection
        if scale(y, rho) != reference:
            raise ValueError("Nonparallel odd vectors")
        a, b = rows[i]
        ar, br = rows[j]
        constant = a-rho*ar
        slope = b-rho*br
        if slope == 0:
            if constant != 0:
                raise ValueError("Incompatible proportional relation")
        else:
            candidate = -constant/slope
            if candidate <= 0:
                raise ValueError("Nonpositive ratio candidate")
            if z is not None and candidate != z:
                raise ValueError("Inconsistent ratio candidates")
            z = candidate
    return z, reference, j


def forward(rows, charges, lam, z, electric):
    assert lam > 0 and z > 0
    return [scale(electric, q/(lam*shape(row,z))) for q,row in zip(charges, rows)]


def reconstruct(rows, charges, odd, lam, default_z, field_known_nonzero=False):
    z, y, j = identify(rows, charges, odd, field_known_nonzero)
    if z is None:
        z = default_z
    if y is None:
        electric = ZERO if any(charges) else (Fraction(1), Fraction(2), Fraction(3))
    else:
        electric = scale(y, lam*shape(rows[j], z))
    assert lam > 0 and z > 0
    assert forward(rows, charges, lam, z, electric) == odd
    return z, electric


def exact(value):
    return Fraction(value)


def exact_rows(*rows):
    return [tuple(map(exact,row)) for row in rows]


def assert_rejected(rows, charges, odd, **kwargs):
    try:
        identify(rows, charges, odd, **kwargs)
    except ValueError:
        pass
    else:
        raise AssertionError("Incompatible exact odd-vector table accepted")


def main():
    F = Fraction
    rows = exact_rows((1,0), (0,1), (1,2), (3,1))
    charges = list(map(F, (2,-3,5,0)))
    z, lam = F(3,2), F(2)
    electric = (F(6),F(-2),F(4))
    odd = forward(rows, charges, lam, z, electric)
    assert odd == [(6,-2,4), (-6,2,-4), (F(15,4),F(-5,4),F(5,2)), ZERO]
    assert reconstruct(rows, charges, odd, lam, F(1)) == (z,electric)
    assert reconstruct(rows, charges, odd, 2*lam, F(1)) == (z,scale(electric,2))
    for index, replacement in [
        (2,scale(odd[2],F(5,4))),
        (1,scale(odd[1],-1)),
        (1,(F(-6),F(2),F(-5))),
        (1,ZERO),
        (3,(F(1),F(0),F(0))),
    ]:
        broken = odd.copy()
        broken[index] = replacement
        assert_rejected(rows, charges, broken)

    assert reconstruct(rows, charges, [ZERO]*4, lam, F(4)) == (F(4),ZERO)
    assert_rejected(rows, charges, [ZERO]*4, field_known_nonzero=True)
    assert identify(rows, [F(0)]*4,[ZERO]*4,field_known_nonzero=True) == (None,None,None)
    reconstruct(rows,[F(0)]*4,[ZERO]*4,lam,F(4),field_known_nonzero=True)

    # Reference (0,1) exercises the reciprocal pure branch.
    reversed_rows = [rows[1], rows[0], rows[2], rows[3]]
    reversed_charges = [charges[1],charges[0],charges[2],charges[3]]
    reversed_odd = [odd[1],odd[0],odd[2],odd[3]]
    assert reconstruct(reversed_rows,reversed_charges,reversed_odd,lam,F(1)) == (z,electric)

    proportional = exact_rows((1,2),(3,6))
    equal_charge = [F(1),F(1)]
    samples = forward(proportional,equal_charge,lam,z,electric)
    assert identify(proportional,equal_charge,samples)[0] is None
    reconstruct(proportional,equal_charge,samples,F(5),F(7))
    assert_rejected(proportional,equal_charge,[samples[0],scale(samples[1],2)])

    # Nonproportional mixed rows: ratio p2/p1 ranges (1,2).
    # These aligned signals would demand z=0, an infinite z and z=-1/3.
    mixed = exact_rows((1,1),(1,2))
    axis = (F(1),F(0),F(0))
    assert_rejected(mixed,equal_charge,[axis,axis])
    assert_rejected(mixed,equal_charge,[axis,scale(axis,F(1,2))])
    assert_rejected(mixed,equal_charge,[axis,scale(axis,F(2))])
    assert identify(mixed[:1],[F(1)],[axis])[0] is None
    reconstruct(mixed[:1],[F(1)],[axis],F(8),F(5))

    print("PASS R218/F04 signed-charge direction, composition inversion, scale and degenerate branches")


if __name__ == "__main__":
    main()
