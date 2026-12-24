"""R289/F02: the exchanges of FR47-FR62, checked against the premise list.

The entries aimed at, leaving and entering are read off the case pages by hand (table in F02.md).
The script checks which of them have a key, who else uses them and what the list would gain or lose now.
'nokey' names a sentence that a page needs and the list does not hold.
"""
from common import P, KEPT, SUB, users

X = {
    # case: (aimed, leave, enter, nokey)
    "FR47": ("QNT SPC CNT OSP", "CNT OSP", "EGN AEQ IRR", "OEN JSS SPV POWER"),
    "FR48": ("IDN GIT", "", "VPT", "MSL HL2"),
    "FR49": ("CAN CWT CSB", "CAN CWT", "CPS NZT ALU ICP", "BATHINSTANCE MODEINSTANCE"),
    "FR51": ("HOM ISO REL BOO", "", "ISE FLT", ""),
    "FR52": ("ACT", "", "LIN NRM SLS ONC GIV HSR PKT", ""),
    "FR53": ("CON EAF", "", "SFM SEP CLS EFB", ""),
    "FR54": ("BND", "", "", "TMW"),
    "FR55": ("SPC QNT FLO", "", "MCV", ""),
    "FR56": ("CHG IDN BLK GIT", "", "SMX POL IRS HE1 HE2", "MOMENTUM"),
    "FR57": ("OSP CWT CSB CNT KER", "CWT OSP", "LCP GLD NTP ABL ISL CSB EGN AEQ VEC", "RDB JQM LAM LINE"),
    "FR58": ("FLX", "FLX SRM", "MTO NBG ORD LOC DIV SRE MET TOR MIN ZLA STA", ""),
    "FR59": ("INS", "INS", "", "FAD SVC"),
    "FR62": ("ADV INC GIL", "ADV", "MVL NWT", ""),
}


def price(case):
    """Change of the list (all cases) if the older cases were restated: keys out, keys and sentences in."""
    aimed, leave, enter, nokey = (s.split() for s in X[case])
    assert all(k in P for k in aimed + leave + enter), case
    assert not any(k in P for k in nokey), (case, nokey)
    new_keys = [k for k in enter if k not in KEPT and k not in SUB]
    assert not new_keys, (case, new_keys)     # every keyed entry that enters is counted already
    return len(nokey) - len(leave)


def main():
    got = {c: price(c) for c in X}
    assert got == {"FR47": 2, "FR48": 2, "FR49": 0, "FR51": 0, "FR52": 0, "FR53": 0, "FR54": 1,
                   "FR55": 0, "FR56": 1, "FR57": 2, "FR58": -2, "FR59": 1, "FR62": -1}, got
    assert [c for c, v in got.items() if v < 0] == ["FR58", "FR62"]
    # entries that would leave are used only by the cases named
    assert users("CNT") == ["FR04"] and users("OSP") == ["FR20"] and users("INS") == ["FR28"]
    assert users("CAN") == ["FR19", "FR30"] and users("CWT") == ["FR20"]
    assert users("FLX") == ["FR08", "FR27", "FR34"] and users("SRM") == ["FR34"] and users("ADV") == ["FR41"]
    # entries that stay because other cases need them
    for key, least in (("HOM", 6), ("ACT", 9), ("CON", 6), ("BND", 6), ("CSB", 4), ("SPC", 2), ("QNT", 3)):
        assert len(users(key)) >= least, key
    assert {"FR06", "FR40"} <= set(users("BND"))
    for c, v in got.items():
        print(c, "aimed", X[c][0], "| out", X[c][1] or "-", "| net change of the list", f"{v:+d}")
    print("PASS F02")


if __name__ == "__main__":
    main()
