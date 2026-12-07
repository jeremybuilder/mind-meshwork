# Proposals

An AI suggests a change to memory here, one file per change, named `YYYY-MM-DD-<ai>-<topic>.md`.

```
- item_id: proposals/<file name>
- source: <ai>
- filed_at: <UTC time>

# Proposal: <one line>

## Proposed entry
<the exact text for memory/entries/, or the change to an existing entry>

## Why
<the evidence, and what it replaces>
```

The curator (the owner unless `protocols/agents.md` names an AI) accepts it by writing the entry, or rejects it with a one-line reason. A proposal is a suggestion, not a decision. After deciding, the curator adds `## Decision: accepted -> memory/entries/<file>` or `## Decision: rejected: <reason>` to the proposal so it isn't processed again.
