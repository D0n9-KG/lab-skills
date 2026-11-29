# Claim Ledger Format

One file, `lab/claims.md`. One section per claim.

```md
## C<NN>: <the claim, one sentence, in glossary terms>

**Scope**: the data, models and conditions it was tested on. It is not claimed anywhere else.
**Protocol**: pointer, and the hypothesis it answers
**Evidence**: notebook entries, each with a one-line gist
**Caveats**: replicates, single dataset, known confounds
**How it could be wrong**: the most likely failure of this claim

### Status history

- 2026-11-29 hypothesis: raised from H2 in the protocol
- 2026-12-03 proposed: runs 03 to 05 agree (see Evidence)
- 2026-12-04 supported: ratified by the user
```

Statuses: `hypothesis`, `proposed`, `supported`, `refuted`, `inconclusive`, `superseded`.

## Rules

- Status history is append only. A status moves when new evidence arrives, and the line says which evidence.
- `supported` and `refuted` need the user's ratification, and the line says so. The agent proposes; the user decides.
- A status follows the protocol's criteria. A result between the criteria is `inconclusive`, not a soft win.
- A report or paper cites a claim by its ID. A claim with no entry is not reported.
- IDs are sequential and never reused. A withdrawn claim keeps its ID with status `superseded` and a pointer to what replaced it.
