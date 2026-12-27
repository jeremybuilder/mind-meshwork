# Fictional example: two AIs troubleshoot a workshop form

All people, task details and referenced events here are invented. These are walkthrough examples, not real tasks; there are no real links, notifications, or live commit pins. In your private copy, use exact actual file paths and commits and confirm the owner's genuine instructions. A placeholder like `<ask-ref>` means `handoff/...md@<actual commit>`, never literal placeholder text in an active record. See [typed headers](../../protocols/handoff-lifecycle.md#typed-record-headers).

Alex asks Assistant A to diagnose an invented workshop registration form. The printed invitations already contain a QR code for the existing form, so replacing it is not allowed. Alex allows a read-only second opinion and a private test fixture, not changing the live form or emailing attendees.

| Evidence | What the record says |
|---|---|
| `ask` (A → B) | Ask ID `workshop-form-check`; owner Assistant B. Read-only review of a fictional form test. Inspect the test as well as the form. Return once to the named reply path. Deadline in UTC. No live changes. |
| `dispatch` (A → B) | One planned dispatch ID `workshop-check-first`; pinned ask, chosen route, same reply path and expiry. Read back before sending. |
| `dispatch-result` (A → B) | A writes `sent` only after a confirmed notification event. That is not proof B has started. |
| `pickup` (B → A) | B independently checks the genuine owner request and pinned dispatch, confirms scope and claims it once. |
| `checkpoint` (B → A) | B reproduces the failure using a fictional empty/valid form; finds the test used a required field that the actual form no longer has. Records fixture version, checks and pending independent verification. |
| `reply` (B → A) | B proposes correcting the fixture, not removing the real validation. The corrected fictional test still rejects a missing required field and accepts a valid submission. Status `done` for the requested advisory review; actual implementation still needs Alex's approval. |
| `completion-receipt` (A → B) | A reads the exact reply at the pinned version, records that it was received, and presents the recommendation to Alex. No action on the real form. |

## A second branch: the message never arrived

If the signal fails or is uncertain, A records that distinct dispatch outcome and checks the existing event and receiver's records. It does not immediately send another notification. A verified rejection or expiry produces a separate disposition and, when possible, one return notice. If B waits on a real prerequisite, it records a hold with a reason, owner and check time instead of a final reply. If the task moves to another assistant under the already approved scope, it reads the checkpoint, confirms the current owner and resumes only unresolved work. Never pretend a draft or a copied file is a completed handoff.

## What Alex learns

A second opinion can challenge a misleading diagnostic, not just repair what failed. Each assistant can stop, resume or disagree while the owner retains the decision. The record shows what was checked and what still needs approval; it proves no more than the actual evidence.
