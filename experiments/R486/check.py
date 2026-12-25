"""R486: every number in the two N12 notes, at its printed precision, from quadratic_medium.py."""
import quadratic_medium as qm


def span(values):
    """(smallest, largest) lowering in per cent, rounded as printed."""
    return round(100 * min(values)), round(100 * max(values))


def main():
    r = qm.report()

    # first note: baryon weight, envelope, lower edge, dark matter
    assert round(r["f"], 3) == 0.048
    assert abs(r["c_portal"] - 2 / 7) < 1e-15
    assert 0 < min(r["c0_025"]) and 100 * max(r["c0_025"]) <= 2          # "2 % or less"
    assert span(r["portal_025"]) == (7, 12)
    assert span(r["portal_1"]) == (27, 42)
    assert r["edge_portal_1"] < r["edge_portal_025"] < r["edge_free"]    # the lower edge moves down
    assert r["edge_c0_025"] < r["edge_free"]
    assert all(d > 3 * p for d, p in zip(r["dark_025"], r["portal_025"]))  # "several times larger"

    # second note: nucleosynthesis
    assert tuple(round(x, 1) for x in r["bbn_ratio"]) == (1.1, 1.3)
    assert round(r["sigma_frozen"], 1) == 1.2
    assert tuple(round(x, 1) for x in r["sigma_low"]) == (1.4, 1.7)
    assert tuple(round(x, 1) for x in r["sigma_high"]) == (2.0, 2.4)

    # negative controls
    assert qm.matter_coupling(qm.portal_charge(), 0.0) == 0.0
    assert all(qm.envelope_lowering(m, 0.0) == 0.0 for m in qm.MASSES)    # no coupling: the free field
    assert all(abs(x - 1) < 1e-12 for x in qm.annihilation_ratio(0.0, 0.0, (1.0, 0.07)))
    assert abs(r["edge_free"] / 7.55e-30 - 1) < 0.005                     # known free-field edge (R463)
    wrong = qm.matter_coupling(qm.portal_charge(), -0.25)
    assert all(qm.envelope_lowering(m, wrong) < 0 for m in qm.MASSES)     # C < 0 raises the envelope
    assert min(qm.annihilation_ratio(0.0, -0.25, (1.0, 0.07))) < 1        # and reverses the plasma effect

    # sensitivity (not printed by the notes): a strange sigma term of 40 MeV breaks "2 % or less"
    with_s = qm.matter_coupling(0.0, 0.25, f=qm.baryon_weight(qm.SIGMA_UD_MEV + 40.0))
    assert 100 * qm.envelope_lowering(qm.M_LOW, with_s) > 3

    for key in ("f", "c0_025", "portal_025", "portal_1", "dark_025", "edge_free", "edge_c0_025",
                "edge_portal_025", "edge_portal_1", "u_rec", "bbn_ratio", "sigma_frozen", "sigma_low", "sigma_high"):
        print(key, r[key])
    print("PASS R486")


if __name__ == "__main__":
    main()
