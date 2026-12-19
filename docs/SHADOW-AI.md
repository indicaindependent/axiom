# SHADOW AI

### The AI has no vote until it earns one

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/diagrams/shadow-vs-vote-dark.svg">
  <img src="../assets/diagrams/shadow-vs-vote-light.svg" alt="Two by two disagreement table: rows are guards flagged or passed, columns are AI says scam or clean. Cells: both flag; guards only; AI only, which needs a human because it is either a real miss or an AI false positive; both clean. Counts withheld. No vote until the disagreements are reviewed and the operator decides, on the record." width="100%">
</picture>

<details>
<summary>Same diagram as plain text</summary>

```
                      AI says scam        AI says clean
Guards flagged        both flag           guards only
Guards passed         AI only  <── needs  both clean
                      a human: real miss,
                      or AI false positive
Counts withheld. No vote until the disagreements are reviewed
and the operator decides, on the record.
```
</details>

## WHAT IT IS

A language-model scam classifier runs beside the deterministic guards as a **log-only second
opinion**. It reads messages the guards flagged, plus scam-shaped messages they passed, and
writes a verdict to a log.

## WHAT IT CANNOT DO

It never deletes, never times anyone out, and never posts. It has no path to `act()`
([ARCHITECTURE](ARCHITECTURE.md#the-safety-contract)).

## WHY IT EXISTS

v1 put AI in charge and spent its engineering on surviving the AI's failures. v2 asks a better
question first: **what does the AI catch that the rules miss, and what does it get wrong?** The
only honest way to answer is to run both on the same traffic and count the disagreements.

The cell that matters is **AI only**: messages the AI calls a scam and the guards passed. Each
is either a real miss by the guards or a false positive by the AI, and it stays unknown until a
human reviews it. Unreviewed counts are not published.

## PROMOTION

Promotion is not automatic. Giving the AI any vote would be a separate, dated decision by the
operator, recorded the way [GOVERNANCE](GOVERNANCE.md) requires, after the disagreements have
been reviewed.

## TRANSLATE IS NOT ENFORCEMENT

Axiom's other AI feature, Translate, is a convenience for members and touches nothing
([COMMANDS](COMMANDS.md#translate)).
