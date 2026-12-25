"""Fork server: import once, then fork one child per job which executes the driver unchanged."""
import os, sys, json, time
sys.dont_write_bytecode = True
ROOT = sys.argv[1]; DRV = sys.argv[2]; LIST = sys.argv[3]; N = int(sys.argv[4])
os.chdir(ROOT + "/run_std"); sys.path.insert(0, os.getcwd())
import numpy, scipy.interpolate, scipy.integrate
PRE = sys.argv[5].split(",")
for m in PRE:
    __import__(m)
code = compile(open(DRV).read(), DRV, "exec")
jobs = json.load(open(LIST)); d = os.path.dirname(LIST)
res_path = LIST[:-5] + ".res.jsonl"
done = set()
if os.path.exists(res_path):
    done = {json.loads(l)["n"] for l in open(res_path)}
todo = [k for k in jobs if k not in done]
running = {}; t0 = time.time(); cnt = 0
def reap():
    global cnt
    pid, st = os.wait(); name = running.pop(pid)
    of = d + "/w%d.out" % pid
    if st: print("FAIL", name, flush=True); return
    r = json.load(open(of)); os.remove(of); os.remove(d + "/w%d.json" % pid)
    with open(res_path, "a") as f: f.write(json.dumps({"n": name, "Yp": r["Yp"], "DH": r["DH"]}) + "\n")
    cnt += 1
    if cnt % 100 == 0: print(cnt, "/", len(todo), round(time.time() - t0), "s", flush=True)
for k in todo:
    while len(running) >= N: reap()
    pid = os.fork()
    if pid == 0:
        me = os.getpid(); jf = d + "/w%d.json" % me
        json.dump(jobs[k], open(jf, "w"))
        sys.argv = [DRV, jf, d + "/w%d.out" % me]
        try:
            exec(code, {"__name__": "__main__", "__file__": DRV})
        except BaseException as e:
            print(repr(e), file=sys.stderr, flush=True); os._exit(1)
        os._exit(0)
    running[pid] = k
while running: reap()
print("done", cnt, round(time.time() - t0), "s")
