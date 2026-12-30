#!/usr/bin/env python3
"""Quota helper for the /seed skill.

Read-only with respect to everything except two files:
  * the snapshot file written by the `statusline` command
    (default ~/.claude/seed-quota.json, or $SEED_QUOTA_FILE), and
  * the run state file passed with --state (normally memory/.seed-budget.json).

Commands
  statusline [--chain CMD]      Claude Code statusLine command. Saves rate_limits
                                from stdin, then prints CMD's output or a short line.
  read --source claude|codex    Print the current quota reading as JSON.
  start --state P --budget N --source S [--max-rounds R]
                                Begin a run. Telemetry mode if the quota can be
                                read, otherwise converted mode (sub-agent minutes).
  check --state P               Decide whether the next round may start.
  record --state P --minutes M  Record a finished round and its sub-agent minutes.

Only the Python standard library is used.
"""
import argparse
import calendar
import glob
import json
import os
import subprocess
import sys
import tempfile
import time

FLOOR = 10.0              # percent of every window that is never used
MIN_BUDGET, MAX_BUDGET = 5.0, 90.0
MINUTES_PER_PERCENT = 3   # converted mode: 1% of budget = 3 sub-agent minutes
FIRST_ROUND_ESTIMATE = 5.0  # percent of a window assumed for the first round
STALE_SECONDS = 15 * 60   # a reading older than this is not trusted


def snapshot_path():
    return os.environ.get("SEED_QUOTA_FILE") or os.path.join(
        os.path.expanduser("~"), ".claude", "seed-quota.json")


def codex_home():
    return os.environ.get("CODEX_HOME") or os.path.join(os.path.expanduser("~"), ".codex")


def write_json_atomic(path, data):
    folder = os.path.dirname(os.path.abspath(path))
    os.makedirs(folder, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=folder, prefix=".seed-", suffix=".tmp")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    os.replace(tmp, path)


def num(v):
    try:
        f = float(v)
    except (TypeError, ValueError):
        return None
    return f if f == f and abs(f) != float("inf") else None


# ---------- readers ----------

def read_claude(now):
    path = snapshot_path()
    try:
        with open(path, encoding="utf-8") as f:
            snap = json.load(f)
    except (OSError, ValueError):
        return None, "no Claude Code snapshot; install the statusline command"
    if not isinstance(snap, dict):
        return None, "Claude Code snapshot is malformed"
    written = num(snap.get("written_at"))
    if written is None or now - written > STALE_SECONDS:
        return None, "Claude Code snapshot is stale"
    rl = snap.get("rate_limits")
    rl = rl if isinstance(rl, dict) else {}
    windows = {}
    for name in ("five_hour", "seven_day"):
        w = rl.get(name)
        w = w if isinstance(w, dict) else {}
        used, resets = num(w.get("used_percentage")), num(w.get("resets_at"))
        if used is not None and (resets is None or resets > now):
            windows[name] = {"used": max(0.0, min(100.0, used)), "resets_at": resets}
    if not windows:
        return None, "Claude Code snapshot has no rate_limits (needs Pro, Max or Ultra)"
    return windows, None


def _codex_window(w):
    if not isinstance(w, dict):
        return None, None
    used = num(w.get("used_percent", w.get("usedPercent")))
    minutes = num(w.get("window_minutes", w.get("window_duration_mins", w.get("windowDurationMins"))))
    resets = num(w.get("resets_at", w.get("resetsAt")))
    return used, (minutes, resets)


def read_codex(now):
    root = os.path.join(codex_home(), "sessions")
    files = sorted(glob.glob(os.path.join(root, "**", "rollout-*.jsonl"), recursive=True),
                   key=lambda p: os.path.getmtime(p), reverse=True)[:5]
    best = None
    for path in files:
        try:
            with open(path, encoding="utf-8") as f:
                lines = f.readlines()
        except OSError:
            continue
        for line in reversed(lines):
            if '"rate_limits"' not in line:
                continue
            try:
                obj = json.loads(line)
            except ValueError:
                continue
            payload = obj.get("payload") if isinstance(obj, dict) else None
            rl = payload.get("rate_limits") if isinstance(payload, dict) else None
            if not isinstance(rl, dict):
                continue
            stamp = obj.get("timestamp")
            try:
                t = calendar.timegm(time.strptime(stamp[:19], "%Y-%m-%dT%H:%M:%S"))
            except (TypeError, ValueError, OverflowError):
                t = os.path.getmtime(path)
            if best is None or t > best[0]:
                best = (t, rl)
            break
    if best is None:
        return None, "no rate_limits found in Codex session files"
    t, rl = best
    if now - t > STALE_SECONDS:
        return None, "Codex reading is stale"
    windows = {}
    for key in ("primary", "secondary"):
        used, meta = _codex_window(rl.get(key))
        if used is None:
            continue
        minutes, resets = meta
        name = {300: "five_hour", 10080: "seven_day"}.get(int(minutes) if minutes else 0, key)
        if resets is None or resets > now:
            windows[name] = {"used": max(0.0, min(100.0, used)), "resets_at": resets}
    if not windows:
        return None, "Codex rate_limits had no usable window"
    return windows, None


def read(source, now=None):
    now = time.time() if now is None else now
    if source == "claude":
        return read_claude(now)
    if source == "codex":
        return read_codex(now)
    if source == "none":
        return None, "no quota source in this runtime"
    return None, "unknown source"


# ---------- run state ----------

class StateError(Exception):
    pass


def load(path):
    try:
        with open(path, encoding="utf-8") as f:
            state = json.load(f)
    except (OSError, ValueError) as e:
        raise StateError(f"cannot read state file {path}: run start first ({e.__class__.__name__})")
    need = ("mode", "budget", "source", "windows", "rounds", "minutes_used")
    if not isinstance(state, dict) or any(k not in state for k in need):
        raise StateError(f"state file {path} is malformed: run start again")
    return state


def update_windows(state, windows):
    """Track use since the run started, carrying over across window resets."""
    for name, w in windows.items():
        tr = state["windows"].setdefault(name, {"baseline": w["used"], "carry": 0.0,
                                                "last": w["used"], "resets_at": w["resets_at"]})
        if w["resets_at"] and tr["resets_at"] and w["resets_at"] > tr["resets_at"] + 60:
            tr["carry"] += max(0.0, tr["last"] - tr["baseline"])
            tr["baseline"] = 0.0
        tr["last"], tr["resets_at"] = w["used"], w["resets_at"]
        tr["used_since_start"] = round(tr["carry"] + max(0.0, w["used"] - tr["baseline"]), 3)


def to_converted(state, reason):
    if state["mode"] != "converted":
        state["mode"] = "converted"
        state["switch_reason"] = reason
        state["minutes_allowed"] = state["budget"] * MINUTES_PER_PERCENT


def rounds_cap(v):
    n = int(str(v).strip())
    if not 1 <= n <= 999:
        raise argparse.ArgumentTypeError("max rounds must be 1 to 999")
    return n


def cmd_start(a):
    budget = max(MIN_BUDGET, min(MAX_BUDGET, float(a.budget)))
    windows, why = read(a.source)
    state = {"budget": budget, "source": a.source, "started_at": time.time(),
             "windows": {}, "rounds": [], "minutes_used": 0.0,
             "max_rounds": getattr(a, "max_rounds", None)}
    state["mode"] = "telemetry" if windows else "pending"
    if windows:
        update_windows(state, windows)
    else:
        to_converted(state, why)
    write_json_atomic(a.state, state)
    return report(state)


def report(state, extra=None):
    out = {"mode": state["mode"], "budget": state["budget"], "rounds": len(state["rounds"]),
           "max_rounds": state.get("max_rounds"), "minutes_used": state["minutes_used"]}
    if state["mode"] == "telemetry":
        out["windows"] = {k: {"used_since_start": v.get("used_since_start", 0.0),
                              "left": round(100.0 - v["last"], 3)}
                          for k, v in state["windows"].items()}
    else:
        out["minutes_allowed"] = state["minutes_allowed"]
        out["switch_reason"] = state.get("switch_reason")
    if extra:
        out.update(extra)
    print(json.dumps(out, ensure_ascii=False))
    return 0


def cmd_check(a):
    state = load(a.state)
    if state["mode"] == "telemetry":
        windows, why = read(state["source"])
        if not windows:
            to_converted(state, why)
        else:
            update_windows(state, windows)
            r = state["rounds"]
            if len(r) >= 2 and all(x.get("quota_delta", 0) == 0 for x in r[-2:]):
                to_converted(state, "quota reading did not move for two rounds")
    so_far = max(0.0, float(getattr(a, "minutes_so_far", 0) or 0))
    if state["mode"] == "telemetry":
        used = max(v.get("used_since_start", 0.0) for v in state["windows"].values())
        if state.get("round_start") is None:
            state["round_start"] = used
        deltas = [x.get("quota_delta", 0) for x in state["rounds"] if x.get("quota_delta")]
        estimate = max(deltas[-3:]) if deltas else FIRST_ROUND_ESTIMATE
        left = min(100.0 - v["last"] for v in state["windows"].values())
        if used >= state["budget"]:
            ok, reason = False, "budget used"
        elif left - estimate < FLOOR:
            ok, reason = False, "next round would cross the 10% floor"
        else:
            ok, reason = True, "budget left"
        extra = {"can_start": ok, "reason": reason, "used": round(used, 3),
                 "estimate_next": estimate, "left_min": round(left, 3)}
    else:
        ok = state["minutes_used"] + so_far < state["minutes_allowed"]
        extra = {"can_start": ok, "reason": "minutes left" if ok else "budget used",
                 "minutes_this_round": so_far}
    cap = state.get("max_rounds")
    if extra["can_start"] and cap and len(state["rounds"]) >= cap:
        extra.update(can_start=False, reason="round cap reached")
    write_json_atomic(a.state, state)
    return report(state, extra)


def cmd_record(a):
    state = load(a.state)
    minutes = max(0.0, float(a.minutes))
    before = state.get("round_start")
    if before is None:
        before = max((v.get("used_since_start", 0.0) for v in state["windows"].values()), default=0.0)
    if state["mode"] == "telemetry":
        windows, why = read(state["source"])
        if windows:
            update_windows(state, windows)
        else:
            to_converted(state, why)
    after = max((v.get("used_since_start", 0.0) for v in state["windows"].values()), default=0.0)
    state["minutes_used"] = round(state["minutes_used"] + minutes, 2)
    state["rounds"].append({"minutes": minutes, "quota_delta": round(max(0.0, after - before), 3),
                            "at": time.time()})
    state["round_start"] = None
    write_json_atomic(a.state, state)
    return report(state)


def cmd_read(a):
    windows, why = read(a.source)
    print(json.dumps({"available": bool(windows), "windows": windows, "reason": why},
                     ensure_ascii=False))
    return 0


def cmd_statusline(a):
    raw = sys.stdin.read()
    try:
        data = json.loads(raw) if raw.strip() else {}
    except ValueError:
        data = {}
    rl = data.get("rate_limits") if isinstance(data, dict) else None
    if isinstance(rl, dict):
        try:
            write_json_atomic(snapshot_path(), {"written_at": time.time(), "rate_limits": rl})
        except OSError:
            pass
    if a.chain:
        try:
            proc = subprocess.run(a.chain, shell=True, input=raw, text=True,
                                  capture_output=True, timeout=10)
            sys.stdout.write(proc.stdout)
        except (OSError, subprocess.SubprocessError):
            print("seed quota: status line command failed")
        return 0
    parts = []
    for name, label in (("five_hour", "5h"), ("seven_day", "7d")):
        w = (rl or {}).get(name)
        used = num(w.get("used_percentage")) if isinstance(w, dict) else None
        if used is not None:
            parts.append(f"{label} {used:.0f}%")
    print("seed quota " + (" · ".join(parts) if parts else "n/a"))
    return 0


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("statusline"); s.add_argument("--chain")
    s = sub.add_parser("read"); s.add_argument("--source", required=True, choices=["claude", "codex"])
    s = sub.add_parser("start"); s.add_argument("--state", required=True)
    s.add_argument("--budget", required=True, type=lambda v: float(str(v).strip().rstrip("%")))
    s.add_argument("--source", required=True, choices=["claude", "codex", "none"])
    s.add_argument("--max-rounds", type=rounds_cap, default=None,
                   help="optional: stop after this many rounds in this invocation")
    s = sub.add_parser("check"); s.add_argument("--state", required=True)
    s.add_argument("--minutes-so-far", type=float, default=0.0,
                   help="sub-agent minutes already used in the current round")
    s = sub.add_parser("record"); s.add_argument("--state", required=True)
    s.add_argument("--minutes", required=True, type=float)
    a = p.parse_args(argv)
    try:
        return {"statusline": cmd_statusline, "read": cmd_read, "start": cmd_start,
                "check": cmd_check, "record": cmd_record}[a.cmd](a)
    except StateError as e:
        print(json.dumps({"can_start": False, "error": str(e)}, ensure_ascii=False))
        return 1


if __name__ == "__main__":
    sys.exit(main())
