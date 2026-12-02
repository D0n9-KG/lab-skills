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
- **Date everything**, and name the code version a result came from. Where the project uses git, the code is committed before a run so that version is a real commit; a run from a dirty tree says so in its entry.
- **Record failures and dead ends** as fully as successes. A run that did not work is a result: it stops the next session repeating it.
- **Point, don't copy.** Raw outputs, logs and papers are primary sources. They stay where they are, and entries cite them by path or URL. Quote numbers exactly as measured.
- **Facts are the agent's, decisions are the user's.** Record what a run showed. A claim becomes `supported` or `refuted` only when the user ratifies it. Until then it is a proposal.
- **Stop on surprise.** If a result or a research finding differs from what the protocol or the user expected, or shows that something the plan rests on was wrong, record the entry and then stop. Say what was expected and what happened, and wait. Start no further task and rerun nothing with changed settings until the user has decided the way forward.
- **Label exploratory work.** An analysis chosen after seeing results says so.

## When to write

- A run finishes or fails: one entry, before the next run starts.
- A result is analysed: one entry that names the protocol criterion it was compared against.
- A conclusion is proposed: a ledger entry with status `hypothesis` or `proposed`, with pointers to its evidence.
- A claim's evidence changes: append a line to its status history.

An entry is done when every field of its format is filled, or marked `unavailable: <why>`.

## Three kinds of file

- **The present** is kept in one place and rewritten: `GLOSSARY.md` and `lab/STATUS.md` (format: [STATUS-FORMAT.md](./STATUS-FORMAT.md)). Rewrite STATUS at every gate.
- **History** is appended and never rewritten: notebook entries, the ledger's status history, ADRs.
- **Temporary** files expire: handoff files, pilot branches, raw outputs. The retention rules in `docs/agents/research.md` say when. Deleting anything needs the user's approval.

New files go only where the file map in `docs/agents/research.md` allows. Never create a summary, report or notes file: findings go in a notebook entry, and the present state goes in STATUS.

## Closing an effort

An **effort** is one protocol with its tasks and notebook entries. It ends when its claims have reached a status or the user abandons it. Closing is a gate: propose it, and the user decides.

1. Write a `closure` entry: what was asked, what was found, each claim with its status, what the next effort should know, what was left undone.
2. Move `.scratch/<effort>/` to `.scratch/_archive/<effort>/`. Notebook entries stay where they are. Then repair the links the move broke, in both directions: links in the ledger, STATUS and entries that pointed into the old path, and relative links inside the moved files, which sit one directory deeper now. A path is not a finding, so this is the one rewrite that history allows. Run the lint to confirm none is left.
3. Rewrite `lab/STATUS.md`.
4. List the raw outputs the retention rules now allow cleaning up, and ask. Never delete without an answer.

Only open efforts live directly under `.scratch/`.

## Lint

Before each gate, run `python scripts/lab-lint.py` from the project root, using the script in this skill's folder. It reports and never changes a file. Fix what is yours (a missing pointer, a stale STATUS, a file outside the file map). Bring the rest to the user.
