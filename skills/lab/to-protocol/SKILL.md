---
name: to-protocol
description: "Turn the current conversation into a research protocol: hypotheses, design, and the success and failure criteria, fixed before any run."
disable-model-invocation: true
---

This skill takes the current conversation (a grilling session, literature notes, a settled question) and writes the **protocol**: the plan an experiment is judged against. Do NOT interview the user; synthesise what you already know. A gap goes under Open decisions. A gap is never filled by guessing.

The tracker and the project's research conventions (`docs/agents/research.md`) should have been provided to you. If not, tell the user to run `/setup-lab`.

## Process

1. Explore what exists: the glossary, the ADRs in the area, earlier notebook entries and claims, literature notes. Use the glossary's terms throughout.

2. Draft the protocol from the template below. Each hypothesis is **falsifiable**: it names the observation that would refute it.

3. Fix the criteria before anything runs. A criterion changed after results exist is an **amendment**: dated, with its reason, never a silent edit.

4. Gate. Say in plain words what approving this protocol commits the user to, then ask them to check the hypotheses, the baselines and why each is fair, the metrics, and the supported, refuted and inconclusive criteria. Record `Status: draft` until they approve, then `Status: approved` with the date.

5. Publish to the tracker the repo setup configured. Local files go to `.scratch/<effort>/protocol.md`. Suggest `/to-tickets` as the next step.

<protocol-template>

**Status:** draft

## Question

The one question this protocol answers, in glossary terms.

## Hypotheses

H1, H2, and so on. Each one: the claim, what the user expects to see, then "refuted if <observation>". Without a stated expectation a surprise cannot be noticed.

## Prior knowledge

What is already known and where (pointers to literature notes), and what is new here.

## Design

- **Data**: source, version, splits, and how leakage is ruled out.
- **Methods and baselines**: each one, and why the comparison is fair.
- **Metrics**: definition, direction, how computed.
- **Controls and ablations**: what each one isolates.
- **Replicates**: seeds or runs, and the spread that will be reported.

## Criteria

- **Supported if**: the observation that counts as support.
- **Refuted if**: the observation that counts against.
- **Inconclusive if**: what falls between, so a murky result cannot be called a win.

What result would make the user change their mind?

## Checks

The checks that must pass before a run counts (see `docs/agents/research.md`).

## Cost and stop rules

Only what the user has stated: a cost limit, or when to stop and hand back. Leave this section out if nothing was said.

## Out of scope

What this protocol does not try to answer.

## Open decisions

Anything unresolved that needs the user.

## Amendments

Dated changes made after approval, each with its reason.

</protocol-template>

Do NOT put code or file paths in the protocol: they go stale. Pointers to datasets and literature are fine.
