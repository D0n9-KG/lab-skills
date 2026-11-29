# Research Conventions

How the lab skills treat this project. Skills read this file; edit it freely.

## Records

- Protocols: `.scratch/<effort>/protocol.md`
- Notebook entries: `lab/notebook/YYYY-MM-DD-<slug>.md`, append-only (see `lab-notebook`)
- Claim ledger: `lab/claims.md`
- Raw outputs: `<path>`. The primary source: never edited, never copied into notes; notes point at it.

## Provenance per run

Code version, data version, config, seed, command, environment, result path.

Project additions: `<model and API versions, prompt version, hardware, cost>`

## Checks

| Check | Command | Catches |
| --- | --- | --- |
| `<name>` | `<command>` | `<what it catches>` |

## Budget and runs

- Budget: `<compute / API / time>`
- Long jobs: `<where they run, how a finish is noticed>`
- Stop rule: a failed run is retried at most twice, then the user decides.

## Gates

The user decides:

- the research question and the hypotheses
- the protocol, its metrics and its baselines
- the wording of every claim marked `supported` or `refuted`
- any delete, any spend beyond budget, anything sent outside the project

## Vocabulary

| Skill word | Here it means |
| --- | --- |
| ticket, issue | experiment task |
| test | check |
| spec | protocol |
| implement | run the experiment and record it |
| done | a claim has reached a status |
