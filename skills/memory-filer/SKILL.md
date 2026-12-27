---
name: memory-filer
description: File a note, proposal or handoff into the Mind Meshwork repo and read it back at its commit.
---

# Filing into the shared memory

Plain steps any AI can follow. Use them whenever the owner asks you to log, file or remember something, or when your work reaches an outcome worth keeping.

1. **Get the latest.** Pull or read the repo's current main branch.
2. **Check for a duplicate.** Look in `activity/inbox/`, `proposals/` and `memory/entries/` for the same topic. If it's there, update nothing; add only what's new, in a new file.
3. **Pick the place.**
   - Something that happened: `activity/inbox/`.
   - A lasting fact or decision: `proposals/`.
   - An ask for another AI: `handoff/<lane>/`. For advanced evidence, use the optional typed lifecycle format in `protocols/handoff-lifecycle.md`; never mistake a dispatch record or checkpoint for a new ask.
4. **Name it** as the folder's README says, and start it with the header from `memory/README.md`.
5. **Write it plainly.** What happened, why, what changed, what's next. Keep out everything on the "Never file these" list in `SKILL.md`.
6. **Check it.** If you can, run `python3 scripts/check.py`. Fix anything it flags.
7. **Commit** with a one-line message saying what you filed.
8. **Read it back** at the commit you made, and tell the owner the commit. If anything failed, say so plainly and don't claim it was filed.
