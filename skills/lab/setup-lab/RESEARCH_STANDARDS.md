# Research Standards

Read by `/code-review` as the Standards axis, and by any agent running experiments. A rule a script can check belongs in a check, not here (see `/retro`). Edit to fit the project.

## Data

- Test data is never used to choose a method, hyperparameter, prompt or stopping point. Selection uses validation data or cross-validation.
- Splits are fixed before any run and recorded in the protocol. Anything derived from data (normalisation statistics, vocabularies, retrieved examples) is fitted on training data only.
- When the evaluation set is public, check for overlap with training data and with any model's pretraining data.

## Baselines

- Every baseline gets the same data, budget and tuning effort as the proposed method, or the difference is stated.
- A published baseline is reproduced, or its number is cited together with its setup, before it is compared against.

## Evaluation

- Report variance: several seeds or runs and their spread, not one best run. A difference smaller than the spread is not a result.
- Report every run of a configuration, failures included. No run is dropped without a recorded reason.
- Repeated random splits of one dataset overlap, so they are not independent trials. An interval computed from them as if they were understates the uncertainty. Use a variance correction for resampled estimates (for example the Nadeau and Bengio corrected t), or label the interval as split-to-split variation only and let no criterion rest on it.
- An analysis chosen after seeing results is labelled exploratory.
- A metric is defined once, in the glossary, and computed by one function. An LLM judge is validated against human labels before its scores carry a claim.

## Claims

- A claim states its scope: the data, models and conditions it was tested on. It does not extend past them.
- Every claim in a report points to a claim-ledger entry, which points to notebook entries.
- A result that contradicts the hypothesis is recorded and reported as it came out.

## Provenance

- Every reported number can be regenerated from a recorded code version, data version, config and seed.
- Every run is launched from a saved script, and the entry records the exact command. A run typed into a shell or piped in on stdin cannot be regenerated.
- Model, API and prompt versions are pinned and recorded. A stochastic service is re-run, not trusted once.

## Citations

- A paper is cited only after its source has been opened and the cited claim found in it. A citation nobody has opened is marked unverified.
