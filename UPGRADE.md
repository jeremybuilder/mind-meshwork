# Upgrade your private copy from 1.0 to 1.1

You do not need to share any data or connect a new service. The new lifecycle is optional and existing records remain valid.

1. Confirm your copy is private and back it up. Review the release diff from this starter separately; never publish or fork your private copy. Do not replace your personal notes, `core/`, `protocols/agents.md`, `memory/entries/`, `activity/`, `handoff/` working records or `proposals/`.
2. In your private copy, make a separate branch. Review the updated starter instructions, docs, checker, diagram, and fictional examples; apply only the changes you choose. Reconcile any custom instructions by hand, preserving your local rules and existing approved capabilities.
3. Ask an independent AI you already authorize to inspect the exact revision, including the script. It must use read-only access for review. Approve the changes yourself before merging or relying on new instructions.
4. Run `python3 scripts/check.py` and `python3 -m unittest discover -s tests` after reviewing the code. Resolve warnings in context. Checks are structural, not authorization or a security guarantee.
5. Adopt typed records for new complex handoffs one at a time. Leave old, untyped records alone. Try a made-up ask, one pickup, a hold or rejection, and an independent reply/receipt. No real messages or account actions are needed.
6. Decide whether a verified notification route is useful. Nothing in this release creates a workflow, timer, token or new connection. No changes are required to your existing connections or permissions.
