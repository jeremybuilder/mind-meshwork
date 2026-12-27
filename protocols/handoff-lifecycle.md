# Optional handoff lifecycle (v1.1)

Start with the simple handoff in [handoff/README.md](../handoff/README.md). Add these records only when you need to recover work across sessions, check a remote delivery, or avoid repeating it. They are plain-text evidence, not credentials or permission. The starter creates no timers, workflows or remote calls.

![One request, multiple evidence records](../assets/handoff-lifecycle.svg)

## Know which state you are in

| State | Evidence | What it does not prove |
|---|---|---|
| Ask filed | Exact version of an addressed, authorized ask | That anyone has seen it |
| Dispatch planned | A separate immutable record naming the ask and expected route | That a signal was sent |
| Dispatch attempted | Sender records the actual event reference and outcome | That the receiver picked up the task |
| Picked up | Receiver independently checks scope and records ownership | That any work has finished |
| Held / checkpointed | Current owner records current state, blocker and next check | That the ask is complete |
| Answered / refused | Receiver files a pinned reply, or a rejection/expiry disposition | That the sender has received it or the result is accepted |
| Received | Sender reads back the exact result and records its receipt | That an advisory result is approved for implementation |

One owner at a time; one reporter to the human. A notification is a request to look sooner, not authority to act. Keep work and decision rights separate. A reviewer can recommend a change, not approve its adoption for the owner.

## Typed record headers

Use these optional v1.1 headers for new lifecycle records in `handoff/<sender>-to-<receiver>/YYYY-MM-DD-<topic>.md`. A legacy record without `record_type` still uses the original basic format; do not rewrite historical files. The leading `- key: value` lines precede a blank line and prose. All keys below are required for their respective type. Use lowercase hyphen-separated actor IDs and unique ask/dispatch IDs. No personal names, credentials or raw chat text are needed. Timestamps are UTC ISO 8601 (`2026-01-16T10:00:00Z`); an immutable repository reference is `handoff/<lane>/<file>.md@<40- or 64-character lowercase hexadecimal commit>`. Use the actual commit, never a guessed pin. The fictional [worked example](../examples/lifecycle/README.md) explains the shapes without creating active tasks.

Every typed record has `record_type`, `item_id` (exact relative file path), `source`, `to`, `filed_at`, and `ask_id`. Each record is create-only, in the actor's own lane. Additional fields:

| `record_type` | Required additional fields | Meaning |
|---|---|---|
| `ask` | `owner`, `reply_path`, `stop_condition`, `authority_reference`, `expires_at` | Scope, named receiver, separately verifiable authorization and expiry |
| `dispatch` | `dispatch_id`, `in_reply_to`, `route`, `reply_path`, `expires_at` | Pre-signal record, pinned ask; no evidence signal occurred |
| `dispatch-result` | `dispatch_id`, `in_reply_to`, `dispatch_ref`, `status`, `event_reference` | `sent`, `failed` or `uncertain`; a short verified event reference or `none` |
| `pickup` | `dispatch_id`, `in_reply_to`, `dispatch_ref`, `owner` | Receiver verified the source, dispatch and authorization; records the receiver as owner |
| `hold` | `in_reply_to`, `owner`, `reason`, `check_at` | Work is waiting; do not dispatch again just for the hold |
| `checkpoint` | `in_reply_to`, `owner`, `next_action`, `check_at` | Completed and open work; body records pins and verification evidence |
| `reply` | `in_reply_to`, `status`, `next_action` | `done`, `partial`, `blocked` or `declined`; exact ask reply path, `none` when no next action |
| `disposition` | `dispatch_id`, `in_reply_to`, `dispatch_ref`, `status`, `reason` | `rejected` or `expired`; distinct from successful reply, do not run work |
| `completion-receipt` | `in_reply_to`, `result_ref` | Sender verified and read back result; not a new ask or owner approval |

`in_reply_to` always pins the original ask. `dispatch_ref` pins the pre-signal dispatch; `result_ref` pins the reply or disposition. Before dispatch, confirm the ask and pre-signal record are committed and read them back. After the transport returns, record its actual result separately. A successful event is not a pickup. If the result is ambiguous, do not blindly send again; check the matching ask, event and destination first. If a late or duplicate signal arrives, check the original record and prior pickup, checkpoint, hold or terminal result before starting. A rejected or expired dispatch gets one reason in a separate disposition. Do not overwrite the reply path for a rejection. Only a new authorized dispatch may correct a rejection; if the old ask has expired, make a new ask with fresh owner authorization. Do not extend it yourself.

## When an AI gets stuck

Record the known facts, checks performed, what failed and what is still uncertain. Ask a second AI a specific question within the owner's existing scope, pinned to the exact material. Have it challenge the test as well as the work. Keep the original success criteria and verify amendments independently; don't quietly remove controls to make something pass. The [fictional example](../examples/lifecycle/README.md) shows an independent diagnosis that corrects a flawed test without bypassing validation.

## Switch assistants without losing the thread

A checkpoint records the exact version, completed work, verification evidence, failed approaches, unresolved items, next action and decision requiring the human. The outgoing owner files a checkpoint. The original sender then files a new ask, with a new ask_id, to the incoming owner, pinning that checkpoint. The incoming owner picks it up and replies on the new ask's reply path. Never infer consent, re-run a stopped operation, change providers to evade a restriction, or expose more data just because the task was transferred.

## Return and recover

If the original sender can be independently verified and a tested return route covers the outcome, use it once after the receiver files a reply or a rejected/expired disposition. No acknowledgment-only rings, no return-to-a-return loop. If a received signal fails verification, do not act on its content; use already verified dispatch evidence to identify the sender, or record a safe failure and report it once to the human if the sender can't be confirmed. If no route is configured, leave the record for the receiver's next session and tell the human when a due result is blocked. A new request, retry or hold never grants new access or permission.

If the receiver is offline, an authorized periodic read-only check can reconcile missed event references against prior committed records. Preserve unresolved coverage instead of advancing a checkpoint across a gap. Keep one notifier for a material outcome, and avoid duplicating alerts. Never assume a missing reply means no work occurred.

## Run the structural checker

`python3 scripts/check.py` now recognizes typed lifecycle records, checks required fields, timestamps, safe relative paths, actor IDs, pinned-ref syntax, allowed statuses and duplicate per-dispatch/reply/receipt records. It **cannot** prove that a referenced commit exists, a signal was delivered, a sender is authentic, a file is safe, or the human authorized anything. Links, versions, identities and permissions must be verified by the agent and human with existing authorized access. The optional tests are `python3 -m unittest discover -s tests`.
