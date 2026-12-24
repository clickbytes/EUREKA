import subprocess,sys,pathlib
d=pathlib.Path(__file__).parent
for f in ('F01','F02','F03'): subprocess.run([sys.executable,'-B',str(d/(f+'.py'))],check=True)
print('PASS R296 partial (F01, F02, F03)')
