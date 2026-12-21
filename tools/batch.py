"""Local coordinator for frozen formula work. Registry expressions are display data."""
import argparse
import hashlib
import json
import platform
import re
import sqlite3
import subprocess
import sys
import time
import uuid
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from importlib.metadata import version
from pathlib import Path

from passports import ancestry, priorities
from atlas import read_papers, render, unique_object, verify

ROOT = Path(__file__).resolve().parents[1]
OPERATIONS = {
    "invert": "Recover the input. Specify branches, uniqueness and conditioning.",
    "differentiate": "Derive a sensitivity. Specify fixed variables and singular points.",
    "integrate": "Recover a history integral. Identify boundary terms and lost data.",
    "substitute": "Compare a second law. Match units, scope and premises before substitution.",
    "break": "Construct two admissible witnesses or prove why they cannot exist.",
}
PILOT_SHA = "15c78489d582e363649b3e9f290f6e046b60a7f111ff06e0a6a111d70c3ef33d"


def encode(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True)


def digest(value):
    return hashlib.sha256(encode(value).encode()).hexdigest()


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()


def connect(path):
    path.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(path, timeout=30)
    db.row_factory = sqlite3.Row
    db.executescript("""
        CREATE TABLE IF NOT EXISTS batches(
            name TEXT PRIMARY KEY, source TEXT, manifest TEXT);
        CREATE TABLE IF NOT EXISTS jobs(
            id INTEGER PRIMARY KEY, batch TEXT, formula TEXT, operation TEXT,
            state TEXT DEFAULT 'ready', worker TEXT, token TEXT, expires REAL,
            UNIQUE(batch,formula,operation));
        CREATE TABLE IF NOT EXISTS events(
            seq INTEGER PRIMARY KEY, job INTEGER, at REAL, actor TEXT, action TEXT, payload TEXT);
        CREATE TABLE IF NOT EXISTS cache(key TEXT PRIMARY KEY, response TEXT);
    """)
    return db


def catalog():
    papers = read_papers(ROOT)
    verify(ROOT / "atlas/README.md", render(papers))
    nodes = {}
    for paper, data in papers.items():
        for key, text in data["assumptions"].items():
            nodes[f"{paper}/{key}"] = {"premise": text}
        for item in data["equations"]:
            key = f"{paper}/{item['id']}"
            parents = [ref if "/" in ref else f"{paper}/{ref}" for ref in item["parents"]]
            nodes[key] = dict(item, parents=parents, revision=data["revision"])
    return nodes


def closure(nodes, seeds):
    result = {}
    todo = list(seeds)
    while todo:
        key = todo.pop()
        if key not in result:
            result[key] = nodes[key]
            todo.extend(nodes[key].get("parents", []))
    return result


def snapshot(experiment, seeds):
    if not re.fullmatch(r"[A-Z][0-9]+(?:-[A-Za-z0-9]+)?", experiment):
        raise ValueError("Expected experiment ID")
    plan = f"experiments/{experiment}/PLAN.md"
    sha = git("log", "-1", "--format=%H", "HEAD", "--", plan)
    if not sha or git("status", "--porcelain", "--", plan, "papers/*/registry.json", "docs/pins.json"):
        raise ValueError("Commit the plan, pins and registries first")
    nodes = catalog()
    if any(key not in nodes or "expression" not in nodes[key] for key in seeds):
        raise ValueError("Unknown formula ID")
    pins = json.loads((ROOT / "docs/pins.json").read_text())
    manifest = dict(plan=plan, plan_sha=sha, seeds=seeds, nodes=closure(nodes, seeds),
                    pins=pins, operations=OPERATIONS)
    board = priorities(nodes, pins)
    selected = {key: board[key] for key in seeds if key in board}
    if selected:
        if git("status", "--porcelain", "--", "docs/research-priorities.json"):
            raise ValueError("Commit the selected priorities first")
        manifest["priorities"] = selected
    return manifest


def create(db, name, experiment, seeds, expand):
    if not seeds or not name.strip():
        raise ValueError("Supply a batch name and formula IDs")
    if not expand and len(seeds) != 5:
        raise ValueError("Give five ordered formulas or use --expand")
    data = snapshot(experiment, seeds)
    data["expand"] = expand
    with db:
        db.execute("INSERT OR IGNORE INTO batches VALUES(?,?,?)",
                   (name, git("rev-parse", "HEAD"), encode(data)))
        if db.execute("SELECT manifest FROM batches WHERE name=?", (name,)).fetchone()[0] != encode(data):
            raise ValueError("Batch name already frozen with different inputs")
        pairs = ([(key, op) for key in seeds for op in OPERATIONS] if expand
                 else zip(seeds, OPERATIONS))
        db.executemany("INSERT OR IGNORE INTO jobs(batch,formula,operation) VALUES(?,?,?)",
                       [(name, key, op) for key, op in pairs])


def load(db, name, validate=True):
    row = db.execute("SELECT * FROM batches WHERE name=?", (name,)).fetchone()
    if not row:
        raise ValueError("Unknown batch")
    data = json.loads(row["manifest"])
    if validate:
        current = snapshot(Path(data["plan"]).parent.name, data["seeds"])
        if "priorities" not in data:
            # Legacy batches retain exactly the premises and questions frozen at creation.
            current.pop("priorities", None)
        if dict(current, expand=data["expand"]) != data:
            raise ValueError("Stale inputs. Preserve this batch and create a new name.")
    return dict(data, source=row["source"])


def event(db, job, actor, action, payload):
    db.execute("INSERT INTO events(job,at,actor,action,payload) VALUES(?,?,?,?,?)",
               (job, time.time(), actor, action, encode(payload)))


def history(db, job):
    return [dict(row, payload=json.loads(row["payload"])) for row in
            db.execute("SELECT * FROM events WHERE job=? ORDER BY seq", (job,))]


def claim(db, name, actor, seconds, formula=None):
    if not actor.strip() or seconds <= 0:
        raise ValueError("Supply worker name and positive lease seconds")
    with db:
        db.execute("BEGIN IMMEDIATE")
        now = time.time()
        row = db.execute("""SELECT * FROM jobs WHERE batch=? AND
            (state='ready' OR (state='leased' AND expires<=?))
            AND (? IS NULL OR formula=?) ORDER BY id LIMIT 1""",
            (name, now, formula, formula)).fetchone()
        if not row:
            return None
        if row["state"] == "leased":
            event(db, row["id"], row["worker"], "expired", {})
        token = uuid.uuid4().hex
        db.execute("UPDATE jobs SET state='leased',worker=?,token=?,expires=? WHERE id=?",
                   (actor, token, now + seconds, row["id"]))
        event(db, row["id"], actor, "claimed", {"seconds": seconds})
        return dict(id=row["id"], formula=row["formula"], operation=row["operation"], token=token)


def packet(job, data):
    key = job["formula"]
    return dict(job, premise_ids=sorted(ancestry(data["nodes"], key)["premises"]),
                advisory_context=data.get("priorities", {}).get(key, {}),
                protocol=git("show", data["plan_sha"] + ":" + data["plan"]),
                pins=data["pins"], source=data["source"], plan=data["plan"], plan_sha=data["plan_sha"],
                inputs=closure(data["nodes"], [job["formula"]]),
                task=OPERATIONS[job["operation"]],
                instructions="The frozen plan governs. Board questions are advisory. Return JSON strings result, verification, limits. Cite inputs and checks. No file edits or publication.")


def submit(db, name, token, answer, failed=False):
    if not isinstance(answer, dict) or set(answer) != {"result", "verification", "limits"}:
        raise ValueError("Expected result, verification and limits")
    if any(not isinstance(v, str) or not v.strip() for v in answer.values()):
        raise ValueError("All fields require nonempty strings")
    with db:
        db.execute("BEGIN IMMEDIATE")
        row = db.execute("SELECT * FROM jobs WHERE batch=? AND token=? AND state='leased' AND expires>?",
                         (name, token, time.time())).fetchone()
        if not row:
            raise ValueError("Invalid or expired lease")
        state = "failed" if failed else "review"
        db.execute("UPDATE jobs SET state=?,token=NULL,expires=NULL WHERE id=?", (state, row["id"]))
        event(db, row["id"], row["worker"], state, answer)


def review(db, name, job, reviewer, decision, reason):
    if decision not in ("candidate", "reject", "retry"):
        raise ValueError("Invalid decision")
    with db:
        db.execute("BEGIN IMMEDIATE")
        row = db.execute("SELECT * FROM jobs WHERE batch=? AND id=?", (name, job)).fetchone()
        if row and row["state"] in ("reject", "candidate") and decision == "retry":
            if not reviewer.strip() or not reason.strip() or reviewer == row["worker"]:
                raise ValueError("Reopening requires reviewer and reason")
            db.execute("UPDATE jobs SET state='ready' WHERE id=?", (job,))
            event(db, job, reviewer, "reopen", reason)
            return
        if not row or row["state"] not in ("review", "failed"):
            raise ValueError("Job is not awaiting a decision")
        if not reason.strip() or not reviewer.strip() or reviewer == row["worker"]:
            raise ValueError("Require a different reviewer and a reason")
        if decision == "candidate" and row["state"] == "failed":
            raise ValueError("Failed job requires retry or rejection")
        state = "ready" if decision == "retry" else decision
        db.execute("UPDATE jobs SET state=? WHERE id=?", (state, job))
        event(db, job, reviewer, decision, reason)


def control_key(data, operation):
    return digest([data, operation, platform.python_version(), version("sympy"),
                   Path(__file__).with_name("formula_controls.py").read_text(),
                   Path(__file__).read_text()])


def run(db, name, data, workers):
    from formula_controls import ROOT_ID, solve

    if hashlib.sha256((ROOT / "papers/P001/registry.json").read_bytes()).hexdigest() != PILOT_SHA:
        raise ValueError("Revalidate the P001 adapter against this revision")
    if workers < 1:
        raise ValueError("Expected positive worker count")
    jobs = []
    hits = 0
    with ProcessPoolExecutor(max_workers=workers) as pool:
        while job := claim(db, name, "sympy", 300, ROOT_ID):
            key = control_key(data, job["operation"])
            row = db.execute("SELECT response FROM cache WHERE key=?", (key,)).fetchone()
            if row:
                submit(db, name, job["token"], json.loads(row[0]))
                hits += 1
            else:
                future = pool.submit(solve, job["operation"]) if workers > 1 else None
                jobs.append((job, key, future))
        failures = []
        for job, key, future in jobs:
            try:
                answer = future.result() if future else solve(job["operation"])
            except Exception as exc:
                failures.append(job["id"])
                submit(db, name, job["token"], dict(result=repr(exc),
                       verification="Control raised an exception", limits="Unverified"), True)
                continue
            submit(db, name, job["token"], answer)
            with db:
                db.execute("INSERT OR IGNORE INTO cache VALUES(?,?)", (key, encode(answer)))
    if failures:
        raise ValueError(f"Failed jobs {failures}")
    return dict(computed=len(jobs), cached=hits)


def dispatch(args, data):
    """Feed bounded packets to a trusted local executable over stdin."""
    if min(args.workers, args.limit, args.timeout) < 1:
        raise ValueError("Require positive workers, limit and timeout")
    executable = args.adapter.resolve(strict=True)

    def perform(_index):
        db = connect(args.db)
        try:
            job = claim(db, args.name, args.worker, args.timeout + 60)
            if job is None:
                return "idle"
            try:
                request = packet(job, data)
                del request["token"]
                child = subprocess.run([executable], input=encode(request), text=True,
                                       capture_output=True, timeout=args.timeout, check=True)
                answer = json.loads(child.stdout, object_pairs_hook=unique_object)
                submit(db, args.name, job["token"], answer)
                return "review"
            except (OSError, ValueError, subprocess.SubprocessError) as error:
                submit(db, args.name, job["token"], dict(result=str(error),
                       verification="Adapter failed", limits="Unverified"), True)
                return "failed"
        finally:
            db.close()

    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        states = list(pool.map(perform, range(args.limit)))
    print(encode(states))
    if "failed" in states:
        raise ValueError("Inspect failed jobs with export")


def report(db, name, data):
    jobs = []
    for row in db.execute("SELECT * FROM jobs WHERE batch=? ORDER BY id", (name,)):
        item = dict(row)
        del item["token"]
        item["history"] = history(db, row["id"])
        jobs.append(item)
    return dict(batch=name, inputs=data, jobs=jobs)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, default=ROOT / ".eureka/queue.sqlite")
    commands = parser.add_subparsers(dest="command", required=True)
    impact = commands.add_parser("impact")
    impact.add_argument("formula")
    search = commands.add_parser("search")
    search.add_argument("query", nargs="?", default="")
    for command in ("create", "claim", "submit", "review", "run", "dispatch", "status", "export"):
        sub = commands.add_parser(command)
        sub.add_argument("name")
        if command == "create":
            sub.add_argument("experiment")
            sub.add_argument("seeds", nargs="+")
            sub.add_argument("--expand", action="store_true")
        elif command == "claim":
            sub.add_argument("worker")
            sub.add_argument("--seconds", type=int, default=900)
        elif command == "submit":
            sub.add_argument("token")
            sub.add_argument("file", type=Path)
            sub.add_argument("--failed", action="store_true")
        elif command == "review":
            sub.add_argument("job", type=int)
            sub.add_argument("reviewer")
            sub.add_argument("decision", choices=["candidate", "reject", "retry"])
            sub.add_argument("reason")
        elif command == "dispatch":
            sub.add_argument("worker")
            sub.add_argument("adapter", type=Path)
            sub.add_argument("--workers", type=int, default=3)
            sub.add_argument("--limit", type=int, default=5)
            sub.add_argument("--timeout", type=int, default=600)
        elif command == "run":
            sub.add_argument("--workers", type=int, default=1)
    args = parser.parse_args()
    action = args.command
    if action == "impact":
        nodes = catalog()
        if args.formula not in nodes:
            raise ValueError("Unknown ID")
        affected = {args.formula}
        while True:
            children = {key for key, node in nodes.items() if affected.intersection(node.get("parents", []))}
            if children <= affected:
                break
            affected.update(children)
        print(encode(dict(affected=sorted(affected), checks=sorted({
            nodes[key]["check"] for key in affected if "check" in nodes[key]}))))
        return
    if action == "search":
        for key, node in catalog().items():
            if "expression" in node and args.query.casefold() in (key + " " + encode(node)).casefold():
                print(key, node["status"], node["model"], node["expression"])
        return
    db = connect(args.db)
    name = args.name
    if action == "create":
        create(db, name, args.experiment, args.seeds, args.expand)
    data = load(db, name, action not in ("status", "export", "create"))
    if action == "claim":
        job = claim(db, name, args.worker, args.seconds)
        print(encode(packet(job, data) if job else None))
        return
    if action == "submit":
        answer = json.loads(args.file.read_text(), object_pairs_hook=unique_object)
        submit(db, name, args.token, answer, args.failed)
    if action == "review":
        review(db, name, args.job, args.reviewer, args.decision, args.reason)
    if action == "dispatch":
        dispatch(args, data)
    if action == "run":
        print(encode(run(db, name, data, args.workers)))
    if action == "export":
        print(json.dumps(report(db, name, data), indent=2, ensure_ascii=False))
        return
    for row in db.execute("SELECT id,formula,operation,state,worker,expires FROM jobs WHERE batch=? ORDER BY id", (name,)):
        print(*row)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, sqlite3.Error, OSError, subprocess.CalledProcessError) as error:
        sys.exit(str(error))
