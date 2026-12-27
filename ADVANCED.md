# Advanced

None of this is needed to start. Add one piece at a time, once the quick start works.

## A curator

With several AIs, one can tidy memory for you: it reads `proposals/`, writes accepted entries into `memory/entries/` and notes what it rejected and why. Name it in `protocols/agents.md`. You can still overrule it.

## Asks between AIs

One AI can ask another for help by writing a handoff (see `handoff/README.md`). This works without any setup: the receiver sees the ask next time it reads the repo. The owner's original request is what authorises the work, not the handoff. For complex or interrupted tasks, use the optional [handoff lifecycle](protocols/handoff-lifecycle.md) to distinguish a planned dispatch, actual dispatch, pickup, hold, response and verified receipt.

## Scheduled check-ins

Some AI apps can run a job on a schedule, such as a daily look at the repo. Set these up in each AI's own app. This starter can't create them. Write down what you set up in `protocols/agents.md` so the other AIs know.

## Doorbells

A doorbell lets one AI get another's attention straight away, instead of waiting for its next check. In my own setup, opening a pull request with a tag in its title wakes the AI it names.

This starter doesn't ship a working doorbell, because each one depends on the receiving AI's own trigger, a secret, and a GitHub workflow you'd need to secure. Start with handoffs. If you build a doorbell later:

- When the owner is actively waiting for a specific, authorised handoff, file it first. You can then ring the intended AI once, but only if its tested route covers that task. If not, use the fastest documented way to reach that AI and tell the owner if pickup won't be immediate.
- When an AI finishes a handoff it was rung for, it files the reply. It can ring the sender once if the sender has a tested route for completions and the ask allows it. Never ring in answer to a ring-back.
- Record the planned dispatch before ringing and the actual outcome separately. Successful transport does not prove pickup. Stop on uncertainty and reconcile existing evidence before a new authorized attempt.
- When a verified request is rejected or expires, return the reason once through a verified route if available. Do not execute rejected or expired work. If the sender cannot be verified, report a safe failure to the owner rather than ring an arbitrary destination.
- Don't ring for information-only replies, routine notes, or broadcasts. A ring only asks an AI to look sooner. It never grants permission.
- Pass a short reference, never the pull request's text.
- Keep the trigger's secret in GitHub's secret settings, never in a file.
- Give the workflow the least permissions it needs, and never run it on pull requests from forks.
- Avoid `pull_request_target`, and never put PR titles, bodies or branch names directly in a shell `run:` step; pass them through env.

## Backups

A clone on a computer you own is a simple backup. Pull it regularly and check it matches GitHub. Test restore with fictional data; a completed backup alone does not prove recovery works. Keep checkpoints of what has been independently verified and preserve gaps.
