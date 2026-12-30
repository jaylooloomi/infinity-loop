"""Tests for seed_quota.py. Run: python3 -m unittest skills/seed/scripts/test_seed_quota.py"""
import io
import json
import os
import sys
import tempfile
import time
import unittest
from contextlib import redirect_stdout
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seed_quota as q  # noqa: E402


def run(argv, stdin=None):
    out = io.StringIO()
    with redirect_stdout(out):
        if stdin is not None:
            with mock.patch("sys.stdin", io.StringIO(stdin)):
                q.main(argv)
        else:
            q.main(argv)
    return json.loads(out.getvalue()) if out.getvalue().strip().startswith("{") else out.getvalue()


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.snap = os.path.join(self.tmp.name, "snap.json")
        self.state = os.path.join(self.tmp.name, "memory", ".seed-budget.json")
        self.env = mock.patch.dict(os.environ, {"SEED_QUOTA_FILE": self.snap,
                                                "CODEX_HOME": os.path.join(self.tmp.name, "codex")})
        self.env.start()

    def tearDown(self):
        self.env.stop()
        self.tmp.cleanup()

    def claude(self, five, seven=None, resets5=None, written=None):
        now = time.time()
        rl = {"five_hour": {"used_percentage": five, "resets_at": resets5 or now + 3600}}
        if seven is not None:
            rl["seven_day"] = {"used_percentage": seven, "resets_at": now + 86400}
        payload = json.dumps({"rate_limits": rl})
        run(["statusline"], stdin=payload)
        if written is not None:
            with open(self.snap) as f:
                d = json.load(f)
            d["written_at"] = written
            with open(self.snap, "w") as f:
                json.dump(d, f)


class TestClaude(Base):
    def test_statusline_writes_snapshot_and_prints(self):
        out = run(["statusline"], stdin=json.dumps({"rate_limits": {"five_hour": {"used_percentage": 12}}}))
        self.assertIn("5h 12%", out)
        self.assertTrue(os.path.exists(self.snap))

    def test_statusline_chain_passes_stdin(self):
        out = run(["statusline", "--chain", "cat"], stdin='{"rate_limits":{}}')
        self.assertEqual(out, {"rate_limits": {}})

    def test_run_until_budget_used_with_small_overrun(self):
        self.claude(20, 40)
        r = run(["start", "--state", self.state, "--budget", "10", "--source", "claude"])
        self.assertEqual(r["mode"], "telemetry")
        self.assertTrue(run(["check", "--state", self.state])["can_start"])
        self.claude(26, 41)
        run(["record", "--state", self.state, "--minutes", "20"])
        self.assertTrue(run(["check", "--state", self.state])["can_start"])  # 6 < 10
        self.claude(33, 42)  # 13 used: over by one round
        run(["record", "--state", self.state, "--minutes", "20"])
        c = run(["check", "--state", self.state])
        self.assertFalse(c["can_start"])
        self.assertEqual(c["reason"], "budget used")

    def test_floor_is_hard(self):
        self.claude(84)
        run(["start", "--state", self.state, "--budget", "50", "--source", "claude"])
        c = run(["check", "--state", self.state])  # left 16, first estimate 5 -> ok
        self.assertTrue(c["can_start"])
        self.claude(88)
        run(["record", "--state", self.state, "--minutes", "10"])  # delta 4, left 12
        c = run(["check", "--state", self.state])
        self.assertFalse(c["can_start"])
        self.assertIn("10% floor", c["reason"])

    def test_tighter_window_wins(self):
        self.claude(10, 85)
        run(["start", "--state", self.state, "--budget", "50", "--source", "claude"])
        c = run(["check", "--state", self.state])  # 7-day left 15, estimate 5 -> 10, ok
        self.assertTrue(c["can_start"])
        self.claude(30, 88)
        run(["record", "--state", self.state, "--minutes", "10"])
        self.assertFalse(run(["check", "--state", self.state])["can_start"])

    def test_window_reset_carries_use(self):
        now = time.time()
        self.claude(90, resets5=now + 60)
        run(["start", "--state", self.state, "--budget", "20", "--source", "claude"])
        self.claude(95, resets5=now + 60)
        run(["record", "--state", self.state, "--minutes", "5"])
        self.claude(3, resets5=now + 18000)  # window reset
        c = run(["check", "--state", self.state])
        self.assertAlmostEqual(c["used"], 8.0, places=2)

    def test_stale_snapshot_falls_back_to_minutes(self):
        self.claude(20, written=time.time() - 3600)
        r = run(["start", "--state", self.state, "--budget", "10", "--source", "claude"])
        self.assertEqual(r["mode"], "converted")
        self.assertEqual(r["minutes_allowed"], 30)

    def test_no_movement_switches_to_minutes(self):
        self.claude(20)
        run(["start", "--state", self.state, "--budget", "10", "--source", "claude"])
        for _ in range(2):
            self.claude(20)
            run(["record", "--state", self.state, "--minutes", "5"])
        c = run(["check", "--state", self.state])
        self.assertEqual(c["mode"], "converted")
        self.assertTrue(c["can_start"])  # 10 of 30 minutes used


class TestConverted(Base):
    def test_minutes_cap(self):
        r = run(["start", "--state", self.state, "--budget", "200", "--source", "none"])
        self.assertEqual(r["budget"], 90.0)
        self.assertEqual(r["minutes_allowed"], 270)
        run(["record", "--state", self.state, "--minutes", "269"])
        self.assertTrue(run(["check", "--state", self.state])["can_start"])
        run(["record", "--state", self.state, "--minutes", "2"])
        self.assertFalse(run(["check", "--state", self.state])["can_start"])


class TestRoundCap(Base):
    def test_rounds_only(self):
        r = run(["start", "--state", self.state, "--budget", "90", "--source", "none", "--max-rounds", "2"])
        self.assertEqual(r["max_rounds"], 2)
        for _ in range(2):
            self.assertTrue(run(["check", "--state", self.state])["can_start"])
            self.assertTrue(run(["check", "--state", self.state, "--minutes-so-far", "5"])["can_start"])
            run(["record", "--state", self.state, "--minutes", "5"])
        c = run(["check", "--state", self.state])
        self.assertEqual((c["can_start"], c["reason"]), (False, "round cap reached"))

    def test_budget_only_has_no_cap(self):
        r = run(["start", "--state", self.state, "--budget", "90", "--source", "none"])
        self.assertIsNone(r["max_rounds"])
        for _ in range(12):
            run(["record", "--state", self.state, "--minutes", "1"])
        self.assertTrue(run(["check", "--state", self.state])["can_start"])

    def test_budget_first(self):
        run(["start", "--state", self.state, "--budget", "5", "--source", "none", "--max-rounds", "6"])
        run(["record", "--state", self.state, "--minutes", "16"])
        c = run(["check", "--state", self.state])
        self.assertEqual((c["can_start"], c["reason"]), (False, "budget used"))

    def test_cap_first_with_telemetry(self):
        self.claude(20, 40)
        run(["start", "--state", self.state, "--budget", "30", "--source", "claude", "--max-rounds", "1"])
        self.assertTrue(run(["check", "--state", self.state])["can_start"])
        self.claude(22, 40)
        run(["record", "--state", self.state, "--minutes", "5"])
        self.claude(22, 40)
        c = run(["check", "--state", self.state])
        self.assertEqual((c["can_start"], c["reason"]), (False, "round cap reached"))

    def test_bad_cap_rejected(self):
        for bad in ("0", "-1", "x", "1000"):
            with self.assertRaises(SystemExit):
                with redirect_stdout(io.StringIO()), mock.patch("sys.stderr", io.StringIO()):
                    q.main(["start", "--state", self.state, "--budget", "5", "--source", "none", "--max-rounds", bad])


class TestCodex(Base):
    def write_codex(self, used5, used7, stamp=None):
        d = os.path.join(self.tmp.name, "codex", "sessions", "2026", "12", "30")
        os.makedirs(d, exist_ok=True)
        now = time.time()
        stamp = stamp or time.strftime("%Y-%m-%dT%H:%M:%S.000Z", time.gmtime(now))
        line = {"timestamp": stamp, "type": "event_msg", "payload": {"type": "token_count", "rate_limits": {
            "primary": {"used_percent": used5, "window_minutes": 300, "resets_at": now + 3600},
            "secondary": {"used_percent": used7, "window_minutes": 10080, "resets_at": now + 86400}}}}
        with open(os.path.join(d, "rollout-2026-12-30T00-00-00-x.jsonl"), "a") as f:
            f.write(json.dumps({"type": "session_meta"}) + "\n" + json.dumps(line) + "\n")

    def test_reads_latest_line(self):
        self.write_codex(10, 30)
        self.write_codex(12, 31)
        r = run(["read", "--source", "codex"])
        self.assertTrue(r["available"])
        self.assertEqual(r["windows"]["five_hour"]["used"], 12)
        self.assertEqual(r["windows"]["seven_day"]["used"], 31)

    def test_stale_codex_is_unavailable(self):
        self.write_codex(10, 30, stamp="2020-01-01T00:00:00.000Z")
        self.assertFalse(run(["read", "--source", "codex"])["available"])

    def test_missing_codex(self):
        self.assertFalse(run(["read", "--source", "codex"])["available"])


class TestFixes(Base):
    def test_round_cost_counts_all_batches(self):
        self.claude(20)
        run(["start", "--state", self.state, "--budget", "50", "--source", "claude"])
        run(["check", "--state", self.state])      # round start at 0 used
        self.claude(22)
        run(["check", "--state", self.state])      # mid-round batch check
        self.claude(24)
        run(["record", "--state", self.state, "--minutes", "10"])
        with open(self.state) as f:
            st = json.load(f)
        self.assertAlmostEqual(st["rounds"][-1]["quota_delta"], 4.0, places=2)
        self.assertEqual(run(["check", "--state", self.state])["mode"], "telemetry")

    def test_converted_stops_mid_round(self):
        run(["start", "--state", self.state, "--budget", "10", "--source", "none"])
        self.assertTrue(run(["check", "--state", self.state, "--minutes-so-far", "29"])["can_start"])
        self.assertFalse(run(["check", "--state", self.state, "--minutes-so-far", "30"])["can_start"])

    def test_malformed_inputs_do_not_crash(self):
        out = run(["statusline"], stdin="[1, 2]")
        self.assertIn("n/a", out)
        out = run(["statusline"], stdin='{"rate_limits": {"five_hour": 5}}')
        self.assertIn("n/a", out)
        with open(self.snap, "w") as f:
            f.write("[]")
        self.assertFalse(run(["read", "--source", "claude"])["available"])

    def test_missing_state_reports_error(self):
        r = run(["check", "--state", os.path.join(self.tmp.name, "nope.json")])
        self.assertFalse(r["can_start"])
        self.assertIn("run start first", r["error"])

    def test_chain_failure_does_not_crash(self):
        out = run(["statusline", "--chain", "exit 3"], stdin="{}")
        self.assertEqual(out, "")


if __name__ == "__main__":
    unittest.main()
