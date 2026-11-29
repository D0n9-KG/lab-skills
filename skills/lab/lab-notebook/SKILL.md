---
name: lab-notebook
description: Record experiment runs, results, failures and conclusions in the project's lab notebook and claim ledger. Use when a run finishes or fails, a result is analysed, a conclusion is proposed, or the user asks what has been tried.
---

# Lab Notebook

The project's memory of what was run and what it showed. Two records, both **history**: each states what was true on a date, never what is true now.

- **Notebook entries** record runs and analyses. Format: [ENTRY-FORMAT.md](./ENTRY-FORMAT.md).
- **The claim ledger** records conclusions and the evidence under each. Format: [CLAIMS-FORMAT.md](./CLAIMS-FORMAT.md).

Locations come from `docs/agents/research.md`. The defaults are `lab/notebook/` and `lab/claims.md`. Create them lazily, when there is first something to write.

## Rules

- **Append only.** Add an entry; never rewrite one. A correction is a new entry, and the old entry takes a "Superseded by" marker and nothing else.
- **Date everything**, and name the code version a result came from.
- **Record failures and dead ends** as fully as successes. A run that did not work is a result: it stops the next session repeating it.
- **Point, don't copy.** Raw outputs, logs and papers are primary sources. They stay where they are, and entries cite them by path or URL. Quote numbers exactly as measured.
- **Facts are the agent's, decisions are the user's.** Record what a run showed. A claim becomes `supported` or `refuted` only when the user ratifies it. Until then it is a proposal.
- **Label exploratory work.** An analysis chosen after seeing results says so.

## When to write

- A run finishes or fails: one entry, before the next run starts.
- A result is analysed: one entry that names the protocol criterion it was compared against.
- A conclusion is proposed: a ledger entry with status `hypothesis` or `proposed`, with pointers to its evidence.
- A claim's evidence changes: append a line to its status history.

An entry is done when every field of its format is filled, or marked `unavailable: <why>`.
