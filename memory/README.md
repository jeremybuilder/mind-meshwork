# Memory

Each lasting fact is one file in `memory/entries/`, named `YYYY-MM-DD-<topic>.md`.

Every file in this repo that an AI writes starts with this header:

```
- item_id: <the file's path>
- source: <which AI, or "owner">
- filed_at: <date and time, UTC>
```

A memory entry then says:

```
# <one-line fact>

- status: current | replaced
- confidence: stated by owner | inferred
- evidence: <where it came from, in words; no private links>
- replaces: <older entry, if any>

<A few lines of context: why it matters, what changed.>
```

When a fact changes, write the new entry and mark the old one `replaced`, rather than deleting history.

See `examples/` for an invented sample.
