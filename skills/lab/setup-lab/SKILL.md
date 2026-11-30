---
name: setup-lab
description: Set up a research project for the lab skills. Runs the repo setup, then records where results live, what counts as a check, and which standards reviewers enforce. Run once at the start of each research project.
disable-model-invocation: true
---

# Setup Lab

Configure a research project the way `/setup-matt-pocock-skills` configures a software one. This is a prompt-driven skill: explore, present what you found, confirm with the user, then write.

## Process

### 1. Explore

Read what exists; assume nothing:

- `git remote -v`, `CLAUDE.md` / `AGENTS.md` and any `## Agent skills` block, `GLOSSARY.md`, `docs/agents/`, `.scratch/`, `.gitignore`
- directories such as `lab/`, `notebooks/`, `results/`, `data/`, `outputs/`
- how experiments run today: scripts, configs, a job launcher

### 2. Run the repo setup

Read `../../engineering/setup-matt-pocock-skills/SKILL.md` and follow it for the issue tracker and domain docs, with these defaults:

- **Issue tracker**: the repo setup's own recommendation (GitHub when a remote points there). Offer local markdown when there is no remote. A research ticket is an experiment task.
- **Triage labels**: skip. `triage` handles incoming software issues.
- **Domain docs**: single-context. The glossary holds notation, metrics and datasets as well as concepts.

That setup writes the `## Agent skills` block. Reuse it; never create a second block.

### 3. Interview for research conventions

One section, one answer, then the next. Lead each section with the recommended answer so the user can accept it in a word. Skip a section when exploration already settled it.

**A. Records.** Defaults: notebook entries in `lab/notebook/`, the claim ledger at `lab/claims.md`, protocols at `.scratch/<effort>/protocol.md`. Ask where raw outputs live. They are the **primary source**: usually outside git, never edited, cited by path. Ask how long they are kept, and what the project adds to the **file map**: the only places a markdown file may live. Deleting anything needs the user's approval.

**B. Provenance.** Default fields per run: code version, data version, config, seed, command, environment, result path. Ask what else this project needs (model and API versions, prompt version, hardware, cost).

**C. Checks.** Ask what plays the part of tests here: known-answer checks on toy inputs, leakage checks, seed determinism, reproducing a published baseline. Collect the command for each that exists.

**D. Runs.** Ask only whether runs have a cost worth recording (hardware, paid services, long jobs) and where they run. If not, skip it and write nothing. Everything else about how runs go is agreed with the user when the work comes up.

**E. Gates.** Default: the user decides the research question and hypotheses, the protocol with its metrics and baselines, the wording of each claim, and any delete, overspend or send. Ask what to add or relax.

**F. Vocabulary.** Default mapping for the other skills: ticket = experiment task, test = check, spec = protocol, implement = run and record, done = a claim reaches a status. Ask for corrections.

### 4. Confirm and write

Show drafts and let the user edit before writing:

- `docs/agents/research.md`, from [research-conventions.md](./research-conventions.md)
- `RESEARCH_STANDARDS.md` at the repo root, from [RESEARCH_STANDARDS.md](./RESEARCH_STANDARDS.md). `/code-review` reads it as the Standards axis.
- `.gitignore` lines for the raw-output location and for build caches such as `__pycache__/`, so generated files stay out of the repo
- a `### Research conventions` entry in the existing `## Agent skills` block, pointing at `docs/agents/research.md` and telling agents to read `lab/STATUS.md` first when it exists

Create `lab/` lazily, when `lab-notebook` first has something to write. Check that the written file map covers every markdown file already in the repo; list the ones it does not, and ask whether to move them or add them to the map.

### 5. Done

Name the files written. Say that `/ask-lab` shows the flow, and that re-running this skill is only needed to change these conventions.
