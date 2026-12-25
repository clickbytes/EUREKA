import runpy, pathlib
runpy.run_path(str(pathlib.Path(__file__).resolve().parents[1] / "R467" / "check.py"))
print("PASS R472")
