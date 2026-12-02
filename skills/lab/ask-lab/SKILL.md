---
name: ask-lab
description: Ask which skill or flow fits your research situation. A router over the lab skills and the upstream skills they build on.
disable-model-invocation: true
---

# Ask Lab

You don't remember every skill, so ask. Before stating what a skill does or recommending a step be skipped, read that skill's SKILL.md: the summaries here are for orientation only. A software project (something to ship) is `/ask-matt` territory.

The **main flow** runs question, then evidence, then claim. Each stage ends at a **gate**: a decision only you make.

1. **`/setup-lab`**, once per project. It records where results live, what counts as a check, and which standards the reviewer enforces.
2. **Find the way.** `/wayfinder` when the question is too big or foggy for one session: it charts decision tickets (research, prototype, grilling) until the way is clear. `/research` reads primary sources in a background agent and leaves a cited note. Gate: you set the direction.
3. **Align.** `/grill-with-docs` when the idea fits one session. It leaves `GLOSSARY.md` (terms, notation, metrics) and ADRs for method decisions. Gate: the research question and its **falsifiable** hypotheses.
4. **Pilot.** A question words cannot settle (does it show any signal at small scale?) takes a detour: `/handoff` out, `/prototype` in a fresh session, `/handoff` back with what it showed.
5. **Protocol.** `/to-protocol`: hypotheses, design, and the criteria for supported, refuted and inconclusive, fixed before anything runs. Gate: you approve it.
6. **Plan.** `/to-tickets`: experiment tasks as tracer bullets. The smallest end-to-end run comes first, then widen. Gate: you accept the breakdown.
7. **Run.** `/implement` one task per fresh session. It builds code with `/tdd`, runs the project's checks, and records each run through the `lab-notebook` skill. A wrong or unstable result goes to `/diagnosing-bugs`. A result that is not what you expected stops the flow: nothing further runs until you and the agent have talked it through and decided the way forward, which may mean amending the protocol, reopening the grilling, or dropping the line.
8. **Review.** `/code-review` against the protocol (Spec axis) and `RESEARCH_STANDARDS.md` (Standards axis), by a different model family where you can.
9. **Conclude.** The `lab-notebook` claim ledger. Gate: you ratify what each claim says. Then rewrite `lab/STATUS.md`.
10. **Close, then loop or write up.** Close the effort: a closure entry, then archive its tasks (`lab-notebook` has the steps). Then back to step 3 or 2, or into writing, where every sentence traces to a ledger entry.

The flow is not a straight line. When evidence knocks out a candidate (a method, a dataset, a hypothesis), go back to the step that produced it, not to the start, and record the rejected candidate and the evidence as an ADR so nobody researches it again.

## Alongside

- `/wait-what`: a message did not land. `/teach`: learn a concept over several sessions, grounded in the project's glossary.
- `/to-questionnaire`: the missing knowledge is in someone else's head (an advisor, a collaborator).
- `/retro`: after a stage, or after a session that went sideways. It proposes changes to the environment. A mechanical mistake (a leak, a banned shortcut) becomes a check; only judgement calls become standards. You review every proposal.
- `/handoff`: a new harness, a new directory, a colleague.

## Context hygiene

Keep steps 3 to 6 in one unbroken context window. Each run starts fresh from its task. At a phase boundary, follow the tree in `../../engineering/ask-matt/PHASE-BOUNDARIES.md`.

## Before every gate

Have the agent run the lab lint (`lab-notebook` says how) and fix what it reports. Then say in your own words what you are deciding and why the alternatives lost. If you cannot, ask `/wait-what` or start `/teach` before deciding. Agents may propose; a gate you cannot explain is a gate you did not pass.
