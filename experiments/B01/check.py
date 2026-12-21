"""Focused API checks for tools.batch; uses only temporary SQLite state."""
import json
from argparse import Namespace
import sqlite3
import multiprocessing
import tempfile
import time
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import batch


def worker_claim(args):
    path, name, actor = args
    db = batch.connect(Path(path))
    try:
        return batch.claim(db, name, actor, 30)
    finally:
        db.close()


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def raises(fn, contains=None):
    try:
        fn()
    except (ValueError, sqlite3.Error) as exc:
        if contains and contains not in str(exc):
            raise AssertionError(f"Expected {contains!r}, got {exc!r}")
        return str(exc)
    raise AssertionError("Expected an exception")


def main():
    seed = "P050/F01"
    with tempfile.TemporaryDirectory(prefix="b01-check-") as temp:
        path = Path(temp) / "queue.sqlite"
        db = batch.connect(path)
        batch.create(db, "cross", "B01", [seed], expand=True)
        manifest = batch.load(db, "cross")
        require(manifest["seeds"] == [seed], "load lost ordered seeds")
        require("P049/F04" in manifest["nodes"], "cross-paper ancestry missing")
        require("P050/A01" in manifest["nodes"], "local premise missing")
        require(len(db.execute("select * from jobs where batch='cross'").fetchall()) == 5,
                "expanded operation count incorrect")
        require(batch.load(db, "cross")["source"] == batch.git("rev-parse", "HEAD"),
                "source commit provenance mismatch")
        require(batch.control_key(manifest, "invert") != batch.control_key(dict(manifest, plan_sha="changed"), "invert"), "stale cache key")
        ans = {"result":"ok", "verification":"checked", "limits":"conditional"}
        raises(lambda: batch.create(db, "cross", "B01", ["P001/F01"], expand=True), "different inputs")
        raises(lambda: batch.create(db, "short", "B01", [seed], expand=False), "five ordered")
        raises(lambda: batch.load(db, "absent"), "Unknown batch")
        raises(lambda: batch.claim(db, "cross", " ", 1), "worker name")
        raises(lambda: batch.claim(db, "cross", "w", 0), "positive lease")

        # A concurrent wave must allocate each job once.
        db.close()
        with multiprocessing.get_context("spawn").Pool(8) as pool:
            claims = pool.map(worker_claim, [(str(path), "cross", f"w{i}") for i in range(8)])
        require(sum(c is not None for c in claims) == 5, "concurrent claim duplication/loss")
        require(len({c["id"] for c in claims if c}) == 5, "duplicate job claimed concurrently")
        db = batch.connect(path)
        job = min((c for c in claims if c), key=lambda task: task["id"])
        packet = batch.packet(job, manifest)
        require(packet["plan_sha"] == manifest["plan_sha"] and seed in packet["inputs"], "packet provenance/input missing")
        raises(lambda: batch.submit(db, "cross", job["token"], {"result":"x"}), "Expected result")
        # Reject self-review, then retry and preserve the failed attempt in history.
        batch.submit(db, "cross", job["token"], ans, failed=True)
        raises(lambda: batch.review(db, "cross", job["id"], next(f"w{i}" for i, c in enumerate(claims) if c and c["id"] == job["id"]), "retry", "again"), "different reviewer")
        batch.review(db, "cross", job["id"], "reviewer", "retry", "redo failed control")
        retried = batch.claim(db, "cross", "worker2", 30, formula=job["formula"])
        require(retried and retried["id"] == job["id"], "retry did not return job to queue")
        batch.submit(db, "cross", retried["token"], ans)
        batch.review(db, "cross", job["id"], "reviewer2", "candidate", "independently checked")
        hist = batch.history(db, job["id"])
        require([e["action"] for e in hist] == ["claimed", "failed", "retry", "claimed", "review", "candidate"],
                f"history lost/order wrong: {[e['action'] for e in hist]}")
        require(hist[1]["payload"] == ans, "submission evidence missing from history")
        raises(lambda: batch.review(db, "cross", job["id"], "reviewer3", "candidate", "late"), "not awaiting")

        # Lease expiry recovers the same job; the old token cannot submit.
        batch.create(db, "lease", "B01", [seed], expand=True)
        lease = batch.claim(db, "lease", "expirer", .03)
        require(lease, "no job available for expiry check")
        time.sleep(.05)
        recovered = batch.claim(db, "lease", "rescuer", 30, formula=lease["formula"])
        require(recovered and recovered["id"] == lease["id"], "expired lease not recovered")
        raises(lambda: batch.submit(db, "lease", lease["token"], ans), "Invalid or expired")
        require([e["action"] for e in batch.history(db, lease["id"])][:2] == ["claimed", "expired"], "expiry not recorded")
        batch.submit(db, "lease", recovered["token"], ans)
        batch.review(db, "lease", recovered["id"], "independent", "reject", "control not accepted")

        batch.review(db, "lease", recovered["id"], "coordinator", "retry", "disputed")
        require(batch.history(db, recovered["id"])[-1]["action"] == "reopen", "missing reopen")
        batch.create(db, "adapter", "B01", [seed], expand=True)
        adapter = Path(temp) / "adapter"
        adapter.write_text("""#!/usr/bin/env python3
import json
import sys
packet = json.load(sys.stdin)
assert "token" not in packet
print(json.dumps(dict(result=packet["operation"], verification="fixture", limits="test only")))
""")
        adapter.chmod(0o700)
        args = Namespace(db=path, name="adapter", worker="fixture", adapter=adapter,
                         workers=3, timeout=10, limit=5)
        batch.dispatch(args, batch.load(db, "adapter"))
        jobs = batch.report(db, "adapter", manifest)["jobs"]
        require(all(j["state"] == "review" for j in jobs), "adapter failure")
        batch.review(db, "adapter", jobs[0]["id"], "reviewer", "retry", "malformed fixture")
        adapter.write_text("#!/bin/sh\necho invalid\n")
        args.limit = 1
        raises(lambda: batch.dispatch(args, batch.load(db, "adapter")), "failed jobs")
        require(batch.history(db, jobs[0]["id"])[-1]["action"] == "failed", "lost failure")

        # Alter frozen manifest in the DB to emulate changed pins/plan; validated load must reject.
        row = db.execute("select manifest from batches where name='cross'").fetchone()
        changed = json.loads(row[0])
        changed["pins"] = {"changed": True}
        db.execute("update batches set manifest=? where name='cross'", (batch.encode(changed),))
        db.commit()
        raises(lambda: batch.load(db, "cross"), "Stale inputs")
        require(batch.load(db, "cross", validate=False)["pins"] == {"changed": True}, "forensic unvalidated load unavailable")
        print("PASS: create/load/packet, concurrent unique claims, validation, submit/review/history, retry, lease recovery, cross-paper closure, stale-manifest detection")
        db.close()


if __name__ == "__main__":
    main()
