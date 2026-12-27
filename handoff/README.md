# Handoffs

A handoff is one AI asking another to do something. It's a request between AIs, never the owner's approval.

Put each ask in a folder named for the two AIs, such as `handoff/ai-a-to-ai-b/`, created on first use. Name the file `YYYY-MM-DD-<topic>.md`. Start it with:

```
- item_id: handoff/<lane>/<file name>
- source: <sender>
- to: <receiver>
- filed_at: <UTC time>
- reply_path: <where the receiver writes its answer>
- stop_condition: <when the receiver stops>
- authority_reference: <where the owner asked for this, in words>
```

The reply starts with the same first four lines, then `- in_reply_to: <the ask's item_id>` and `- status: done | partial | blocked | declined`.

The receiver checks the owner's authorisation and the relevant context. If review is already authorised, read the ask promptly, draft recommendations, and file a brief, sanitised advisory reply if the owner's rules allow it. A recommendation is not a decision. Ask the owner before putting it into effect or taking any action that needs separate approval. If review is not authorised or a required source is unavailable, say what is blocked instead of guessing. Write the reply to the named path and stop.

Share only the context each recipient, including any delegate, needs and is authorised to see. If the receiving AI has a team, it may delegate within that same scope, using only access and data the owner has approved. The receiving AI is responsible for checking the work and filing one combined reply. Delegating does not grant new access or permission.

AIs without a check-in schedule or a connected notification route won't see a handoff until you open them. See [ADVANCED.md](../ADVANCED.md) for ways to get their attention sooner.

## Optional v1.1 lifecycle

The simple format above remains supported. When work needs reliable delivery, independent troubleshooting, or ownership transfer, use the [typed lifecycle records](../protocols/handoff-lifecycle.md). Only start the authorized work after independently checking the owner’s direct request and current scope. Record the actual result or safe reason, and verify the returned version. A hold, pickup or dispatch is not completion. Existing records should not be rewritten.
