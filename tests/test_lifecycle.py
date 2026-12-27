"""Invented offline test records; never put real user data in fixtures."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from check_lifecycle import check_records, split_pin, utc_time, valid_path
from check import safe_file

ASK = "handoff/assistant-a-to-assistant-b/2026-01-16-workshop-ask.md"
REPLY = "handoff/assistant-b-to-assistant-a/2026-01-16-workshop-reply.md"
DISPATCH = "handoff/assistant-a-to-assistant-b/2026-01-16-workshop-dispatch.md"
RESULT = "handoff/assistant-a-to-assistant-b/2026-01-16-workshop-dispatch-result.md"
PICKUP = "handoff/assistant-b-to-assistant-a/2026-01-16-workshop-pickup.md"
HOLD = "handoff/assistant-b-to-assistant-a/2026-01-16-workshop-hold.md"
CHECKPOINT = "handoff/assistant-b-to-assistant-a/2026-01-16-workshop-checkpoint.md"
DISPOSITION = "handoff/assistant-b-to-assistant-a/2026-01-16-workshop-rejected.md"
RECEIPT = "handoff/assistant-a-to-assistant-b/2026-01-16-workshop-receipt.md"
# Fake hashes are only parser fixtures. No actual commit is claimed.
ASK_PIN = ASK + "@" + "a" * 40
DISPATCH_PIN = DISPATCH + "@" + "b" * 40
REPLY_PIN = REPLY + "@" + "c" * 40
FILED = "2026-01-16T10:00:00Z"
LATER = "2026-01-16T12:00:00Z"


def doc(path, kind, **extra):
    source, to = ("assistant-a", "assistant-b") if "/assistant-a-to-assistant-b/" in path else ("assistant-b", "assistant-a")
    h = {"record_type": kind, "item_id": path, "source": source, "to": to,
         "filed_at": FILED, "ask_id": "workshop-check"}
    h.update(extra)
    return "\n".join(f"- {k}: {v}" for k, v in h.items()) + "\n\n# Fictional fixture\n"


def base():
    return {
        ASK: doc(ASK, "ask", owner="assistant-b", reply_path=REPLY, stop_condition="Return one read-only review.", authority_reference="Fictional owner request", expires_at=LATER),
        DISPATCH: doc(DISPATCH, "dispatch", dispatch_id="one", in_reply_to=ASK_PIN, route="fictional reviewed route", reply_path=REPLY, expires_at=LATER),
        RESULT: doc(RESULT, "dispatch-result", dispatch_id="one", in_reply_to=ASK_PIN, dispatch_ref=DISPATCH_PIN, status="sent", event_reference="fictional-event-one"),
        PICKUP: doc(PICKUP, "pickup", dispatch_id="one", in_reply_to=ASK_PIN, dispatch_ref=DISPATCH_PIN, owner="assistant-b"),
        HOLD: doc(HOLD, "hold", in_reply_to=ASK_PIN, owner="assistant-b", reason="Awaiting fictional fixture", check_at=LATER),
        CHECKPOINT: doc(CHECKPOINT, "checkpoint", in_reply_to=ASK_PIN, owner="assistant-b", next_action="Inspect last test result", check_at=LATER),
        REPLY: doc(REPLY, "reply", in_reply_to=ASK_PIN, status="done", next_action="none"),
        RECEIPT: doc(RECEIPT, "completion-receipt", in_reply_to=ASK_PIN, result_ref=REPLY_PIN),
    }


class LifecycleTests(unittest.TestCase):
    def test_complete_sequence(self):
        self.assertEqual(check_records(base()), [])

    def test_legacy_unchanged(self):
        self.assertEqual(check_records({ASK: "- item_id: old\n- source: old\n- filed_at: now\n"}), [])

    def test_paths(self):
        self.assertTrue(valid_path(ASK))
        for bad in ["../" + ASK, "/" + ASK, "handoff/../example.md", "handoff//assistant-a-to-assistant-b/2026-01-16-ask.md", "https://example.invalid/file", ASK.replace("/", "\\")]:
            with self.subTest(bad=bad):
                self.assertFalse(valid_path(bad))

    def test_pin_syntax(self):
        self.assertIsNotNone(split_pin(ASK_PIN))
        self.assertIsNotNone(split_pin(ASK + "@" + "f" * 64))
        for bad in [ASK, ASK + "@abcd", ASK + "@" + "A"*40, "../" + ASK_PIN, "file:///tmp/test@" + "a"*40]:
            self.assertIsNone(split_pin(bad))

    def test_time(self):
        self.assertIsNotNone(utc_time(FILED))
        for v in ["2026-02-30T10:00:00Z", "2026-01-16T10:00:00", "2026-01-16T10:00:00-05:00", "2026-01-16T25:00:00Z"]:
            self.assertIsNone(utc_time(v))

    def mutate(self, path, original, replacement, expected):
        records = base()
        records[path] = records[path].replace(original, replacement, 1)
        self.assertTrue(any(expected in p[2] for p in check_records(records)))

    def test_missing_field(self):
        self.mutate(ASK, "- authority_reference: Fictional owner request\n", "", "missing authority_reference")

    def test_duplicate_header(self):
        self.mutate(ASK, "- owner: assistant-b", "- owner: assistant-b\n- owner: assistant-b", "duplicate lifecycle header")

    def test_actor_mismatch(self):
        self.mutate(ASK, "- source: assistant-a", "- source: assistant-c", "lane actors")

    def test_expiry(self):
        self.mutate(ASK, LATER, FILED, "expires_at must be after")

    def test_dispatch_pin(self):
        self.mutate(PICKUP, DISPATCH_PIN, DISPATCH_PIN[:-1], "invalid immutable reference")

    def test_send_requires_event(self):
        self.mutate(RESULT, "fictional-event-one", "none", "sent dispatch requires")

    def test_failed_and_uncertain(self):
        for status in ("failed", "uncertain"):
            records = base()
            records[RESULT] = records[RESULT].replace("status: sent", "status: " + status).replace("fictional-event-one", "none")
            self.assertEqual(check_records({RESULT: records[RESULT]}), [])

    def test_bad_reply_status(self):
        self.mutate(REPLY, "status: done", "status: sent", "invalid lifecycle status")

    def test_blocked_has_next_action(self):
        self.mutate(REPLY, "status: done", "status: blocked", "needs a next action")

    def test_duplicate_dispatch(self):
        records = base()
        second = DISPATCH.replace("-dispatch.md", "-dispatch-again.md")
        records[second] = records[DISPATCH].replace(DISPATCH, second, 1)
        self.assertTrue(any("duplicate logical" in p[2] for p in check_records(records)))

    def test_duplicate_reply(self):
        records = base()
        second = REPLY.replace("-reply.md", "-extra-reply.md")
        records[second] = records[REPLY].replace(REPLY, second, 1)
        self.assertTrue(any("duplicate logical" in p[2] for p in check_records(records)))

    def test_local_ask_conflicting_id(self):
        self.mutate(PICKUP, "ask_id: workshop-check", "ask_id: other", "local ask reference type or ID mismatch")

    def test_local_dispatch_conflicting_id(self):
        self.mutate(PICKUP, "dispatch_id: one", "dispatch_id: conflicting", "local dispatch reference")

    def test_local_ask_reply_mismatch(self):
        alt = REPLY.replace("-reply.md", "-wrong-path.md")
        self.mutate(ASK, "reply_path: " + REPLY, "reply_path: " + alt, "reply does not match")

    def test_disposition_is_not_reply(self):
        records = base()
        records.pop(REPLY)
        records.pop(RECEIPT)
        records[DISPOSITION] = doc(DISPOSITION, "disposition", dispatch_id="one", in_reply_to=ASK_PIN, dispatch_ref=DISPATCH_PIN, status="expired", reason="Fictional expired request")
        self.assertEqual(check_records(records), [])

    def test_wrong_kind_receipt(self):
        self.mutate(RECEIPT, REPLY_PIN, ASK_PIN, "local result reference")

    def test_prose_is_not_header(self):
        records = base()
        records[ASK] += "\n- record_type: fabricated\n- owner: ignored\n"
        self.assertEqual(check_records(records), [])

    def test_no_secret_values_in_result(self):
        records = base()
        records[ASK] = records[ASK].replace("- source: assistant-a", "- source: !PRIVATE_VALUE!")
        self.assertNotIn("PRIVATE_VALUE", str(check_records(records)))

    def test_checker_does_not_follow_symlinks(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d) / "repo"
            root.mkdir()
            outside = Path(d) / "outside.txt"
            outside.write_text("fictional data")
            (root / "normal.md").write_text("fictional note")
            (root / "link.md").symlink_to(outside)
            (root / "directory").symlink_to(Path(d), target_is_directory=True)
            self.assertTrue(safe_file(str(root), "normal.md"))
            self.assertFalse(safe_file(str(root), "link.md"))
            self.assertFalse(safe_file(str(root), "directory/outside.txt"))
            self.assertFalse(safe_file(str(root), "../outside.txt"))

    def test_checker_integration(self):
        # Checker's entry point must retain the basic checks and pass the starter.
        root = Path(__file__).resolve().parents[1]
        result = subprocess.run([sys.executable, str(root / "scripts/check.py")], cwd=root, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("0 to fix", result.stdout)

if __name__ == "__main__":
    unittest.main()
