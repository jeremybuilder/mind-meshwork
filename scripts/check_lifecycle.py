"""Offline structural checks for optional typed handoff records.

No network, subprocess, or execution of record contents. A syntactically valid
pin or record is not proof of authorization, identity, or remote delivery.
"""
from datetime import datetime, timezone
import re
from pathlib import PurePosixPath

ID = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
FILENAME = re.compile(r"\d{4}-\d{2}-\d{2}-[a-z0-9]+(?:-[a-z0-9]+)*\.md\Z")
SHA = re.compile(r"(?:[a-f0-9]{40}|[a-f0-9]{64})\Z")
UTC = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d{1,6})?Z\Z")
HEADER = re.compile(r"- ([a-z][a-z0-9_]*):\s*(.*?)\s*\Z")
COMMON = {"record_type", "item_id", "source", "to", "filed_at", "ask_id"}
FIELDS = {
    "ask": {"owner", "reply_path", "stop_condition", "authority_reference", "expires_at"},
    "dispatch": {"dispatch_id", "in_reply_to", "route", "reply_path", "expires_at"},
    "dispatch-result": {"dispatch_id", "in_reply_to", "dispatch_ref", "status", "event_reference"},
    "pickup": {"dispatch_id", "in_reply_to", "dispatch_ref", "owner"},
    "hold": {"in_reply_to", "owner", "reason", "check_at"},
    "checkpoint": {"in_reply_to", "owner", "next_action", "check_at"},
    "reply": {"in_reply_to", "status", "next_action"},
    "disposition": {"dispatch_id", "in_reply_to", "dispatch_ref", "status", "reason"},
    "completion-receipt": {"in_reply_to", "result_ref"},
}
STATUSES = {
    "dispatch-result": {"sent", "failed", "uncertain"},
    "reply": {"done", "partial", "blocked", "declined"},
    "disposition": {"rejected", "expired"},
}
DISPATCH_TYPES = {"dispatch", "dispatch-result", "pickup", "disposition"}


def valid_path(value):
    """Only a canonical relative handoff lane path, never an arbitrary path."""
    if not isinstance(value, str) or "\\" in value or "//" in value:
        return False
    p = PurePosixPath(value)
    parts = p.parts
    return (len(parts) == 3 and parts[0] == "handoff" and
            bool(ID.fullmatch(parts[1])) and "-to-" in parts[1] and
            bool(FILENAME.fullmatch(parts[2])) and value == p.as_posix())


def split_pin(value):
    if not isinstance(value, str) or value.count("@") != 1:
        return None
    path, sha = value.split("@")
    return (path, sha) if valid_path(path) and SHA.fullmatch(sha) else None


def utc_time(value):
    if not isinstance(value, str) or not UTC.fullmatch(value):
        return None
    try:
        return datetime.fromisoformat(value[:-1] + "+00:00").astimezone(timezone.utc)
    except ValueError:
        return None


def read_header(text):
    """Only leading fields are meaningful. Do not treat prose as instructions."""
    fields, duplicates, malformed = {}, set(), False
    for line in text.lstrip().splitlines():
        if not line.strip() or not line.startswith("- "):
            break
        m = HEADER.fullmatch(line)
        if not m:
            malformed = True
            continue
        key, val = m.groups()
        if key in fields:
            duplicates.add(key)
        else:
            fields[key] = val
    return fields, duplicates, malformed


def check_records(documents):
    """Return [(path, line, rule)], with no value of a potentially secret field."""
    problems, records, seen = [], {}, {}

    def fail(path, rule):
        problems.append((path, 1, rule))

    for path, text in sorted(documents.items()):
        if not path.startswith("handoff/") or not path.endswith(".md") or path.endswith("/README.md"):
            continue
        h, duplicates, malformed = read_header(text)
        if "record_type" not in h:
            continue  # Legacy files are intentionally not migrated.
        kind = h["record_type"]
        if kind not in FIELDS:
            fail(path, "unknown lifecycle record type")
            continue
        if malformed:
            fail(path, "malformed lifecycle header line")
        if duplicates:
            fail(path, "duplicate lifecycle header field")
        missing = [field for field in sorted(COMMON | FIELDS[kind]) if not h.get(field)]
        for field in missing:
            fail(path, "lifecycle header missing " + field)
        for field in ("source", "to", "ask_id", "dispatch_id", "owner"):
            if field in h and not ID.fullmatch(h[field]):
                fail(path, "invalid lifecycle " + field)
        if not valid_path(path) or h.get("item_id") != path:
            fail(path, "item_id must be the canonical filing path")
        if h.get("source") and h.get("to"):
            lane = h["source"] + "-to-" + h["to"]
            if h["source"] == h["to"] or PurePosixPath(path).parts[1:2] != (lane,):
                fail(path, "source and to must match distinct lane actors")
        for field in ("filed_at", "expires_at", "check_at"):
            if field in h and utc_time(h[field]) is None:
                fail(path, "invalid UTC timestamp: " + field)
        started = utc_time(h.get("filed_at"))
        for field in ("expires_at", "check_at"):
            later = utc_time(h.get(field))
            if started is not None and later is not None and later <= started:
                fail(path, field + " must be after filed_at")
        for field in ("in_reply_to", "dispatch_ref", "result_ref"):
            if field in h and not split_pin(h[field]):
                fail(path, "invalid immutable reference: " + field)
            elif field in h and split_pin(h[field])[0] == path:
                fail(path, "lifecycle reference cannot point to itself")
        if "reply_path" in h:
            reply = h["reply_path"]
            lane = h.get("to", "") + "-to-" + h.get("source", "")
            if not valid_path(reply) or PurePosixPath(reply).parts[1:2] != (lane,) or reply == path:
                fail(path, "reply_path must be a distinct path in the reverse lane")
        if kind in STATUSES and h.get("status") not in STATUSES[kind]:
            fail(path, "invalid lifecycle status")
        if kind == "ask" and h.get("owner") != h.get("to"):
            fail(path, "ask owner must be the named receiver")
        if kind in {"pickup", "hold", "checkpoint"} and h.get("owner") != h.get("source"):
            fail(path, "owner must match the record source")
        if kind == "dispatch-result" and h.get("status") == "sent" and h.get("event_reference") == "none":
            fail(path, "sent dispatch requires an event reference")
        if kind == "reply" and h.get("status") != "done" and h.get("next_action") == "none":
            # A terminal decline can have no next step; note why in prose.
            if h.get("status") in {"partial", "blocked"}:
                fail(path, "partial or blocked reply needs a next action")
        if kind in {"ask", "reply"}:
            key = (kind, h.get("ask_id"))
        elif kind in DISPATCH_TYPES:
            key = (kind, h.get("ask_id"), h.get("dispatch_id"))
        elif kind == "completion-receipt":
            key = (kind, h.get("ask_id"), h.get("result_ref"))
        else:
            key = None
        if key is not None and all(key):
            if key in seen:
                fail(path, "duplicate logical lifecycle record")
            else:
                seen[key] = path
        records[path] = h

    # Cross-check records that are available in the current working copy.
    # This is NOT a lookup of the pinned historical commit. External or older
    # pins require independent readback. A local conflict merits inspection.
    for path, h in records.items():
        kind = h["record_type"]
        ap = split_pin(h.get("in_reply_to"))
        if ap and ap[0] in records:
            ask = records[ap[0]]
            if ask["record_type"] != "ask" or ask.get("ask_id") != h.get("ask_id"):
                fail(path, "local ask reference type or ID mismatch")
            else:
                if kind in {"dispatch", "dispatch-result", "completion-receipt"}:
                    pair = (ask.get("source"), ask.get("to"))
                elif kind in {"pickup", "reply", "disposition"}:
                    pair = (ask.get("to"), ask.get("source"))
                else:
                    pair = None  # Transfers and checkpoints may change owner.
                if pair is not None and pair != (h.get("source"), h.get("to")):
                    fail(path, "local ask actor mismatch")
                if kind == "reply" and ask.get("reply_path") != path:
                    fail(path, "reply does not match local ask reply_path")
                if kind == "dispatch" and (h.get("reply_path") != ask.get("reply_path") or h.get("expires_at") != ask.get("expires_at")):
                    fail(path, "dispatch reply path or expiry differs from local ask")
        dp = split_pin(h.get("dispatch_ref"))
        if dp and dp[0] in records:
            d = records[dp[0]]
            if (d["record_type"] != "dispatch" or d.get("ask_id") != h.get("ask_id") or
                    d.get("dispatch_id") != h.get("dispatch_id") or d.get("in_reply_to") != h.get("in_reply_to")):
                fail(path, "local dispatch reference type, ID or ask pin mismatch")
        rp = split_pin(h.get("result_ref"))
        if rp and rp[0] in records:
            result = records[rp[0]]
            if (result["record_type"] not in {"reply", "disposition"} or
                    result.get("ask_id") != h.get("ask_id") or result.get("in_reply_to") != h.get("in_reply_to")):
                fail(path, "local result reference type, ID or ask pin mismatch")
    return problems
