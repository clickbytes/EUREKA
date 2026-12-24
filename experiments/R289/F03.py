"""R289/F03: the propositions on minimal lists, checked on all small propositional examples."""
from itertools import product, combinations

ATOMS = 3
WORLDS = list(product((0, 1), repeat=ATOMS))


def models(sentences):
    """A sentence is a set of worlds (its truth set). Models of a list: worlds in all of them."""
    out = set(WORLDS)
    for s in sentences:
        out &= s
    return out


def entails(sentences, q):
    return models(sentences) <= q


ALL = [frozenset(w for i, w in enumerate(WORLDS) if mask >> i & 1) for mask in range(2 ** len(WORLDS))]


def needed_all(S, q):
    return entails(S, q) and all(not entails(S[:i] + S[i + 1:], q) for i in range(len(S)))


def main():
    a = frozenset(w for w in WORLDS if w[0])
    b = frozenset(w for w in WORLDS if w[1])
    c = frozenset(w for w in WORLDS if w[2])
    imp = lambda x, y: (frozenset(WORLDS) - x) | y

    # P1: if every sentence of S is needed, no proper sublist gives q (every list of 3 sentences, sample of q)
    pool = [a, b, c, imp(a, b), imp(b, c), imp(a, c), a & b, a | b, frozenset(WORLDS) - a]
    checked = 0
    for S in combinations(pool, 3):
        S = list(S)
        for q in ALL:
            if needed_all(S, q):
                for r in range(3):
                    for T in combinations(S, r):
                        assert not entails(list(T), q)
                checked += 1
    assert checked > 50

    # Limit 1: a shorter list with other sentences exists (join the list, or take q itself)
    S, q = [a, imp(a, b)], b
    assert needed_all(S, q) and needed_all([S[0] & S[1]], q) and needed_all([q], q)

    # P2: two lists, each with every sentence needed, whose union has a removable sentence
    S1, q1 = [a], a
    S2, q2 = [b, imp(b, a)], a & b
    assert needed_all(S1, q1) and needed_all(S2, q2)
    union = [a, b, imp(b, a)]
    assert entails(union[1:], a)                               # a follows from the other two
    assert entails(union[1:], q1) and entails(union[1:], q2)   # both results survive without it

    # P3: R and N give q exactly when N gives (R -> q); (R -> q) itself does the job
    for R in (a, b, imp(a, b), a | c):
        for q in ALL[::11]:
            weakest = imp(R, q)
            assert entails([R, weakest], q)
            for N in ALL[::5]:
                assert entails([R, N], q) == (N <= weakest)
    # negative control: a sentence that does not imply R -> q does not give q
    assert not entails([a, c], b) and not c <= imp(a, b)

    # a sentence that contradicts R passes the test for every q: consistency must be asked
    R, N = a, frozenset(WORLDS) - a
    assert not models([R, N]) and all(entails([R, N], q) for q in ALL)

    # one new sentence can replace two: N must imply both (R_i -> q_i)
    R1, q1, R2, q2 = a, b, a, c
    N = imp(R1, q1) & imp(R2, q2)
    assert entails([R1, N], q1) and entails([R2, N], q2)
    print("PASS F03")


if __name__ == "__main__":
    main()
