# Research Conventions

How the lab skills treat this project. Skills read this file; edit it freely.

## Records

- Protocols: `.scratch/<effort>/protocol.md`
- Notebook entries: `lab/notebook/YYYY-MM-DD-<slug>.md`, append-only (see `lab-notebook`)
- Claim ledger: `lab/claims.md`
- Present state: `lab/STATUS.md`, rewritten at every gate (see `lab-notebook`)
- Literature notes: `lab/literature/<topic>.md`, with citations
- Raw outputs: `<path>`. The primary source: never edited, never copied into notes; notes point at it.

## Provenance per run

Code version, data version, config, seed, command, environment, result path.

Project additions: `<model and API versions, prompt version, hardware, cost>`

## Checks

| Check | Command | Catches |
| --- | --- | --- |
| `<name>` | `<command>` | `<what it catches>` |

## Runs

Only if there is something worth recording: where runs happen, anything with a cost. Otherwise leave this section out.

- `<where runs happen, and any cost worth tracking>`

## Gates

The user decides:

- the research question and the hypotheses
- the protocol, its metrics and its baselines
- the wording of every claim marked `supported` or `refuted`
- any delete, any spend the user has not agreed, anything sent outside the project

## Vocabulary

| Skill word | Here it means |
| --- | --- |
| ticket, issue | experiment task |
| test | check |
| spec | protocol |
| implement | run the experiment and record it |
| done | a claim has reached a status |

## File map

Markdown files may live only in these places. The lint script reports any other.

- `README.md`, `CLAUDE.md`, `AGENTS.md`, `GLOSSARY.md`, `RESEARCH_STANDARDS.md`
- `docs/**`
- `lab/notebook/*.md`, `lab/claims.md`, `lab/STATUS.md`, `lab/literature/*.md`
- `.scratch/*/protocol.md`, `.scratch/*/map.md`, `.scratch/*/issues/*.md`, `.scratch/_archive/**`
- `<project additions>`

A new kind of file needs the user's approval. Never create a summary, report or notes file: findings go in a notebook entry, and the present state goes in `lab/STATUS.md`.

## Retention

- Raw outputs: `<keep | archive when the effort closes | delete N days after the claims are ratified>`. Deleting needs the user's approval.
- Pilot and prototype branches: kept until the effort closes, then listed for the user to delete.
- Handoff files: temporary, no action.
