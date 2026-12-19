## What this changes

<!-- One focused change. What, and why. -->

## Class

- [ ] A. Docs and wording
- [ ] B. Commands and tools
- [ ] C. Behaviour (needs a design note and shadow mode)
- [ ] E. Emergency (reviewed after the fact)

Class D (calibration and security) never comes through a public pull request.

## Reviewer checklist

Every box must be answered before approval.

- [ ] **Fail closed on enforcement, fail open on speech.** If this breaks, Axiom stops acting rather than acting wrongly.
- [ ] **No keyword decides alone.** A new guard acts on structure, not on the presence of a word.
- [ ] **Evidence before action.** Evidence is saved before anything is removed or anyone is notified.
- [ ] **No automatic bans or strikes.** A human still makes every ban and strike decision.
- [ ] **Forward-only.** Past decisions stay judged by the policy in force at the time.
- [ ] **Tested against legitimate traffic.** There is a set of harmless messages this must leave alone, and it passed.
- [ ] **Nothing secret published.** No thresholds, patterns, prompts, model names, identifiers or tokens. The leak-check workflow passes.
- [ ] **Undo plan.** The exact way to revert this is written below.
- [ ] **Who could be wrongly caught** is written below.

## Who could be wrongly caught

## How it was tested

## How to undo it

## Credit

<!-- Who suggested it, who built it. Leave blank to stay unnamed. -->
