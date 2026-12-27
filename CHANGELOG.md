# Changelog

## 1.1 (proposed release)

- Optional, backward-compatible handoff lifecycle: immutable ask and dispatch records, dispatch outcomes, pickup, holds, checkpoints, final replies, rejection/expiry dispositions and receipts.
- A practical fictional troubleshooting and recovery example, plus a model-agnostic diagram.
- Ownership transfer by checkpoint plus a new ask, readback, missed-delivery handling and one notifier; no automatic actions or new permissions.
- Structural checker validates v1.1 records, with local test fixtures; original checks remain and symbolic-link paths are rejected before reading.
- Upgrade instructions for existing private copies. No workflows, API keys, external dependencies, private implementation, or attempted automation installation.

## 1.0

- Initial plain-text starter, memory curation, handoffs, independent review, security guide and basic checker.
