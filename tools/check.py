"""Offline symbolic regression and provenance checks. Never evaluate registry strings."""
import json
import subprocess
import sys
from pathlib import Path
import sympy as s

from atlas import read_papers, render, verify

ROOT = Path(__file__).resolve().parents[1]

analytical = "--analytical" in sys.argv
papers = read_papers(ROOT)
atlas = render(papers)

z, p = s.symbols("z p", real=True)
a, U, m, c = s.symbols("a U m c", positive=True)
r = s.sqrt(1+z**2)
f = 1+s.log(s.cosh(a*z))/a
l = f.subs(a, 1)
H = U*f.subs(z, p*c/U)
fixed = H.subs(U, a*m*c**2)
def norm(h):
    return s.diff(h,z)**2 + (h-z*s.diff(h,z))**2

tests = {
    "newton": [s.diff(U+p**2/(2*m),p)-p/m],
    "root": [r**2-z**2-1, s.diff(r,z)-z/r, s.limit(s.diff(r,z),z,s.oo)-1],
    "norm": [norm(r)-1, (1+z**2)*s.diff(r,z)-z*r],
    "offset": [s.diff(f,z,2).subs(z,0)-a, s.diff(fixed,a)-m*c**2,
               s.diff(fixed,p)-c*s.tanh(p/(m*c))],
    "log": [s.diff(l,z)-s.tanh(z), s.limit(s.diff(l,z),z,s.oo)-1],
    "series": [s.series(r,z,0,8).removeO()-(1+z**2/2-z**4/8+z**6/16),
               s.series(l,z,0,8).removeO()-(1+z**2/2-z**4/12+z**6/45),
               s.series(l-r,z,0,8).removeO()-z**4/24+29*z**6/720]
}
for name, residuals in tests.items():
    for value in residuals:
        if s.simplify(value) != 0:
            raise ValueError((name,value))
    print("PASS",name)
if not analytical and not 1.0869 < float(norm(l).subs(z,2)) < 1.0870:
    raise ValueError("Negative control unexpectedly passed the norm")
if not analytical:
    print("z=2: R, L, L norm",*[float(x.subs(z,2)) for x in (r,l,norm(l))])
scripts = {
    "reproduction": "R00/reproduction",
    "R01": "R01",
    "R60": "R60",
    "R61": "R61",
    "R61E": "R61/extension",
    "R62": "R62",
    "R63": "R63",
    "R66": "R66",
    "R67": "R67",
    "R68": "R68",
    "R69": "R69",
    "R70": "R70",
    "R71": "R71",
    "R72": "R72",
    "R73": "R73",
    "R74": "R74",
    "R75": "R75",
    "R76": "R76",
    "R77": "R77",
    "R78": "R78",
    "R79": "R79",
    "R80": "R80",
    "R81": "R81",
    "R82": "R82",
    "R83": "R83",
    "R84": "R84",
    "R85": "R85",
    "R86": "R86",
    "R87": "R87",
    "R88": "R88",
    "R89": "R89",
    "R90": "R90",
    "R91": "R91",
    "R92": "R92",
    "R93": "R93",
    "R94": "R94",
    "R95": "R95",
    "R96": "R96",
    "R97": "R97",
    "R98": "R98",
    "R99": "R99",
    "R100": "R100",
    "R101": "R101",
    "R102": "R102",
    "R103": "R103",
    "R104": "R104",
    "R105": "R105",
    "R106": "R106",
    "R107": "R107",
    "R108": "R108",
    "R109": "R109",
    "R110": "R110",
    "R111": "R111",
    "R112": "R112",
    "R113": "R113",
    "R114": "R114",
    "R115": "R115",
    "R116": "R116",
    "R117": "R117",
    "R118": "R118",
    "R119": "R119",
    "R120": "R120",
    "R121": "R121",
    "R122": "R122",
    "R127": "R127",
    "R131": "R131",
    "R128": "R128",
    "R129": "R129",
    "R130": "R130",
    "R135": "R135",
    "R136": "R136",
    "R132": "R132",
    "R133": "R133",
    "R134": "R134",
    "R137": "R137",
    "R138": "R138",
    "R139": "R139",
    "R140": "R140",
    "R141": "R141",
    "R146": "R146",
    "R147": "R147",
    "R148": "R148",
    "R149": "R149",
    "R150": "R150",
    "R151": "R151",
    "R160": "R160",
    "R161": "R161",
    "R162": "R162",
    "R164": "R164",
    "R165": "R165",
    "R166": "R166",
    "R167": "R167",
    "R190": "R190",
    "R191": "R191",
    "R192": "R192",
    "R193": "R193",
    "R194": "R194",
    "R195": "R195",
    "R196": "R196",
    "R197": "R197",
    "R198": "R198",
    "R199": "R199",
    "R200": "R200",
    "R212": "R212",
    "R213": "R213",
    "R214": "R214",
    "R217": "R217",
    "R218": "R218",
    "R219": "R219",
    "R220": "R220",
    "R221": "R221",
    "R222": "R222",
    "R223": "R223",
    "R224": "R224",
    "R225": "R225",
    "R226": "R226",
    "R227": "R227",
    "R228": "R228",
    "R229": "R229",
    "R230": "R230",
    "R231": "R231",
    "R232": "R232",
    "R233": "R233",
    "R234": "R234",
    "R235": "R235",
    "R236": "R236",
    "R237": "R237",
    "R238": "R238",
    "R239": "R239",
    "R240": "R240",
    "R241": "R241",
    "R242": "R242",
    "R243": "R243",
    "R244": "R244",
    "R245": "R245",
    "R246": "R246",
    "R247": "R247",
    "R248": "R248",
    "R249": "R249",
    "R250": "R250",
    "R251": "R251",
    "R252": "R252",
    "R253": "R253",
    "R254": "R254",
    "R255": "R255",
    "R256": "R256",
    "R258": "R258",
    "R259": "R259",
    "R260": "R260",
    "R261": "R261",
    "R257": "R257",
    "R262": "R262",
    "R263": "R263",
    "R264": "R264",
    "R265": "R265",
    "R266": "R266",
    "R267": "R267",
    "R268": "R268",
    "R269": "R269",
    "R270": "R270",
    "R271": "R271",
    "R272": "R272",
    "R273": "R273",
    "R274": "R274",
    "R275": "R275",
    "R276": "R276",
    "R277": "R277",
    "R278": "R278",
    "R279": "R279",
    "R280": "R280",
    "R281": "R281",
    "R282": "R282",
    "R283": "R283",
    "R284": "R284",
    "R285": "R285",
    "R286": "R286",
    "R287": "R287",
    "R288": "R288",
    "R289": "R289",
    "R290": "R290",
    "R291": "R291",
    "R292": "R292",
    "R293": "R293",
    "R294": "R294",
    "R295": "R295",
    "R334": "R334",
    "R335": "R335",
    "R336": "R336",
    "R338": "R338",
    "R339": "R339",
    "R344": "R344",
    "R534": "R534",
    "R579": "R579", "R607": "R607", "R609": "R609", "R610": "R610", "R611": "R611",

}
checks = {row["check"] for paper in papers.values() for row in paper["equations"]}
pilot = {row["check"] for row in papers["P001"]["equations"]}
if not set(tests) <= pilot or checks - tests.keys() - scripts.keys():
    raise ValueError("Check coverage mismatch")
# B05 reads the generated catalog before the final consistency check.
path = ROOT / "atlas/README.md"
if "--write" in sys.argv:
    path.write_text(atlas, encoding="utf-8")
analytical_checks = {"R607", "R609", "R610", "R611", "R127", "R128", "R129", "R130", "R131", "R132", "R133", "R134", "R135", "R136", "R137", "R138", "R139", "R140", "R141", "R146", "R147", "R148", "R149", "R150", "R151", "R160", "R161", "R162", "R164", "R165", "R166", "R167", "R190", "R191", "R192", "R193", "R194", "R195", "R196", "R197", "R198", "R199", "R200", "R212", "R213", "R214", "R217", "R218", "R219", "R220", "R221", "R222", "R223", "R224", "R225", "R226", "R227", "R228", "R229", "R230", "R231", "R232", "R233", "R234", "R235", "R236", "R237", "R238", "R239", "R240", "R241", "R242", "R243", "R244", "R245", "R246", "R247", "R248", "R249", "R250", "R251", "R252", "R253", "R254", "R255", "R256", "R258", "R259", "R260", "R261", "R257", "R262", "R263", "R264", "R265", "R266", "R267", "R268", "R269", "R270", "R271", "R272", "R274", "R275", "R276", "R277", "R273", "R278", "R279", "R280", "R281", "R282", "R283", "R284", "R285", "R286", "R287", "R288", "R289", "R290", "R291", "R292", "R293", "R294", "R295", "R334", "R335", "R336", "R338", "R339", "R344", "R534", "R579"}
if analytical:
    subprocess.run([sys.executable, ROOT/"tools/atlas_coverage.py"], check=True, cwd=ROOT)
    subprocess.run([sys.executable, ROOT/"tools/premises.py"], check=True, cwd=ROOT)
    subprocess.run([sys.executable, ROOT/"tools/translation.py"], check=True, cwd=ROOT)
    subprocess.run([sys.executable, ROOT/"experiments/B05/check.py"], check=True, cwd=ROOT)
    print("PASS analytical workflow (legacy scripts skipped)")
for name, folder in scripts.items():
    if name in checks and (not analytical or name in analytical_checks):
        script = ROOT / "experiments" / folder / "check.py"
        subprocess.run([sys.executable, script], check=True, stdout=subprocess.DEVNULL)
        print("PASS", name)
if analytical:
    # These studies have proofs and tests but no separate paper registry.
    for study in ("R142", "R143", "R144", "R145", "R152", "R153", "R154", "R155", "R156", "R157", "R158", "R159", "R163", "R168", "R169", "R170", "R171", "R172", "R173", "R174", "R175", "R176", "R177", "R178", "R179", "R180", "R181", "R182", "R183", "R184", "R185", "R186", "R187", "R188", "R189", "R201", "R202", "R203", "R204", "R205", "R206", "R207", "R208", "R209", "R210", "R215", "R298", "R299", "R300", "R301", "R302", "R303", "R304", "R305", "R306", "R307", "R308", "R309", "R310", "R311", "R312", "R313", "R314", "R297",
                  "R315", "R316", "R317", "R318", "R319", "R320", "R321", "R322", "R323", "R324", "R325", "R326",
                  "R327", "R328", "R329", "R330", "R331", "R332",
                  "R333", "R334", "R335", "R336", "R337", "R338", "R339", "R340", "R341", "R342", "R343", "R344", "R345", "R346", "R347", "R348", "R349", "R350", "R351", "R352", "R353",
                  "R354", "R355", "R356", "R357", "R358", "R359", "R360", "R361", "R362", "R363", "R364",
                  "R365", "R366", "R367", "R368", "R369", "R370", "R371", "R372", "R373", "R374", "R375",
                  "R376", "R377", "R378", "R379", "R380", "R381", "R382", "R383", "R384", "R385", "R386",
                  "R387", "R388", "R389", "R390", "R391", "R392", "R393", "R394", "R395", "R396",
                  "R397", "R398", "R399", "R400", "R401", "R402", "R403", "R404", "R405", "R406",
                  "R407", "R408", "R409", "R410", "R411", "R412", "R413", "R414", "R415",
                  "R416", "R417", "R418", "R419", "R420", "R421", "R422",
                  "R423", "R424", "R425", "R426", "R427", "R432",
                  "R433", "R434", "R435", "R437", "R438", "R440", "R441", "R442",
                  "R443", "R444", "R445", "R448", "R449", "R451", "R452", "R453", "R454", "R456", "R458", "R459", "R460", "R462", "R463", "R464", "R467", "R468", "R469", "R470", "R471", "R473", "R474", "R476", "R478", "R479", "R481", "R482", "R483", "R484", "R486", "R487", "R488", "R489", "R490", "R491", "R492", "R495", "R496", "R497", "R498", "R499", "R500", "R503", "R505", "R506", "R507", "R508", "R509",
                  "R510", "R511", "R512", "R513", "R514", "R515", "R516", "R518", "R519", "R520", "R521", "R522", "R523", "R524", "R529", "R530", "R531", "R532",
                  "R549", "R550", "R551", "R552", "R553",
                  "R554", "R555", "R556", "R557", "R558",
                  "R559", "R560", "R561", "R562", "R563",
                  "R564", "R565", "R566", "R567", "R568",
                  "R569", "R570", "R571", "R572", "R573",
                  "R574", "R575", "R576", "R577", "R578",
                  "R580", "R581", "R582", "R583", "R584", "R585", "R586",
                  "R588", "R589", "R590", "R591", "R592", "R593", "R594", "R595", "R596", "R597", "R598", "R599", "R600", "R601", "R602", "R603", "R604", "R605", "R606", "R607",
                  "R612", "R614", "R615"):
        subprocess.run([sys.executable, ROOT/"experiments"/study/"check.py"], check=True, cwd=ROOT)
        print("PASS", study)
verify(path, atlas)
if "--pins" in sys.argv:
    for name,sha in json.loads((ROOT/"docs/pins.json").read_text()).items():
        row = subprocess.check_output(["git","ls-tree","HEAD","related/"+name],cwd=ROOT,text=True)
        if not row.startswith("160000 commit "+sha+"\t"):
            raise ValueError("Pin mismatch: "+name)
    print("PASS gitlinks")
