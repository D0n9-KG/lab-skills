# Notebook Entry Format

One file per entry: `lab/notebook/YYYY-MM-DD-<slug>.md`. Two entries on one day get distinct slugs.

```md
# <Short title: what was run or analysed>

**Date**: YYYY-MM-DD
**Kind**: run | analysis | failure | decision-note | closure
**Task**: pointer to the experiment task and the protocol hypothesis it bears on

## What was done

The command or procedure, in a sentence or two.

## Provenance

- Code version: commit SHA, and whether the tree was clean
- Data version:
- Config: path, or the values inline
- Seed(s):
- Environment: hardware, library versions, model and API versions
- Result path: where the raw output lives

(plus any fields `docs/agents/research.md` adds)

## Result

Numbers as measured, with the spread when there are replicates. Pointers to figures and logs.

## Against the criteria

What was expected, and whether the result matched; if not, say so first. Then the protocol criterion this speaks to and the verdict: met, not met, or inconclusive.

## Next

What this changes. One line.
```

## Rules

- A field that cannot be filled reads `unavailable: <why>`. Never leave it blank.
- The only edits an existing entry takes are a `**Superseded by**: <entry>` line, and a repaired link when a file it points to has moved. The new entry carries `**Supersedes**: <entry>`.
- An entry about a failed run states the failure as observed (error, wrong output, divergence) before any explanation. Explanations are hypotheses and are labelled so.
- A `closure` entry names the effort, lists each claim with its status, says what the next effort should know and what was left undone. Its Provenance section may read `not applicable`.
- Large artefacts are never pasted in. The entry holds the path and, where cheap, a checksum.
