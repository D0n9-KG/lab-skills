# Status Format

One file, `lab/STATUS.md`. It is the **present**: rewritten at each gate, never appended to. History lives in the notebook; this file says where the project stands today. It is also the page the user reads to pick the project back up, so write it for someone who has been away.

```md
# Status

**As of**: YYYY-MM-DD, code version <SHA>

## Question

The research question in one or two sentences.

## Efforts

- <effort name> (open | concluded): where it stands, in one line. Protocol: <pointer>.

## Claims

- C03 supported: the claim, in a line
- C04 proposed: the claim, in a line

## Running now

What is in flight, where, and how a finish is noticed. "Nothing" is a valid answer.

## Next

The next step, and who takes it.

## Waiting on the user

Each decision or gate that needs the user, one line each.
```

## Rules

- Rewrite, never append. Keep it under one page.
- Claim statuses are copied from the ledger. The ledger is the source: never assert a status it does not hold.
- Rewrite at every gate, and at the end of any session that changed something.
- A stale STATUS is worse than none. The lint flags one older than the newest notebook entry.
