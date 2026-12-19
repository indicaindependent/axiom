# AXIOM

### Discord security and moderation. Deterministic by design, AI on probation.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/diagrams/status-board-dark.svg">
  <img src="assets/diagrams/status-board-light.svg" alt="Status: version v2.9, mode enforce, AI role shadow only, docs cover deployments to 2026-12-13, last synced 2026-12-19." width="100%">
</picture>

> [!NOTE]
> This repository publishes the **architecture** of a system running in production. It is a
> specification, not a deployable copy. The calibration is deliberately withheld: no
> thresholds, windows, trigger counts, timeout lengths, patterns, model identifiers, prompts or
> schedules, because documentation of a detector is a manual for evading it. Identifiers are
> placeholdered and every example is synthetic.

Axiom reads a live Discord gateway, runs deterministic guards over what it sees, and acts
through one choke point that can refuse. Its AI sits beside it in shadow, scored against the
rules, with no vote.

**v1 was an AI-first ensemble. It was retired on 2026-09-18 and rebuilt from scratch.** The
history is published, not hidden: [from v1 to v2](docs/GOVERNANCE.md#from-v1-to-v2).

---

## 1. IT IS BUILT NOT TO PUNISH THE INNOCENT

In a technical community, the vocabulary of scams is also the vocabulary of shop talk. So
every guard is designed around what it must leave alone.

| | Guarantee |
| :--- | :--- |
| **Holds, not strikes** | the help-thread guard never punishes on its own; a hit is a hold and a human decides |
| **A human confirms every strike** | and the last rung needs a typed confirmation |
| **Appeals** | members can `/appeal` |
| **Untouchable in code** | the owner, the controllers, bots and staff can never be targeted |
| **Evidence before action** | nothing is deleted until it is in the locker |

Read [FALSE-POSITIVES](docs/FALSE-POSITIVES.md).

## 2. IT ASSUMES ITS OWN AI WILL FAIL

v1 built four layers to survive its AI failing. v2 takes the idea literally: **the AI has no
vote.** It runs as a log-only second opinion, and its disagreements with the rules are counted
before it is ever trusted with anything.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/diagrams/shadow-vs-vote-dark.svg">
  <img src="assets/diagrams/shadow-vs-vote-light.svg" alt="Two by two disagreement table: guards flagged or passed against AI says scam or clean. The AI-only cell needs a human, because each is either a real miss or an AI false positive. Counts withheld. No vote until the disagreements are reviewed and the operator decides, on the record." width="100%">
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

Read [SHADOW-AI](docs/SHADOW-AI.md).

---

## ARCHITECTURE

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/diagrams/architecture-v2-dark.svg">
  <img src="assets/diagrams/architecture-v2-light.svg" alt="Axiom v2 architecture: the Discord gateway feeds one gateway object; messages go to deterministic guards; every action passes one act choke point that refuses while paused, in shadow mode, against a protected target, or without a case note; evidence goes to a private locker first; notes go to the operator's alert desk; a shadow AI lane writes only to a log and has no path to the choke point." width="100%">
</picture>

<details>
<summary>Same diagram as plain text</summary>

```
Discord gateway ──> Gateway object (holds the socket; a scheduled check re-opens it)
                        ├──> Deterministic guards ──> PASS, or ──> act()
                        │       act() refuses when paused, in shadow mode, against a
                        │       protected target, or with no case note (case work)
                        │       act() ──> evidence locker (first), Discord action,
                        │                 operator alert desk, helper bot
                        └╌╌> Shadow AI ╌╌> log only.  No path to act().
Interactions door (signature-verified) ──> commands ──> act()
Operator door (keyed; no key = shut)   ──> case tools ──> act()
```
</details>

| Safety rule | How |
| :--- | :--- |
| **One inbound door** | interactions are signature-verified; anything unsigned is dropped |
| **One choke point** | every action goes through `act()`; there is no second path |
| **Pause works everywhere** | while paused, `act()` refuses every action |
| **Mode is code** | shadow or enforce is a redeploy the operator approves, never a setting |
| **No model in the loop** | the AI lane has no edge to `act()` |

## GUARDS

| Guard | Protects | Outcome |
| :--- | :--- | :--- |
| **Repeat-post** | every channel, from copy-paste promotion | later copies removed; persistent repeats get a brief timeout |
| **Help-thread** (seven signal families) | people asking for help | **hold** only; a human confirms every strike |
| **DM-solicitation watch** | members | a watch note to the operator |
| **Standby** | the AI helper, from members already timed out | the member is placed on Standby |

Read [GUARDS](docs/GUARDS.md).

## TIMELINE

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/diagrams/timeline-dark.svg">
  <img src="assets/diagrams/timeline-light.svg" alt="Timeline, not to scale: 2026-08-26 v1 published; 2026-09-18 v1 retired; 2026-11-11 v2.0 rebuilt on the edge; 2026-11-27 case system; 2026-12-05 v2.2 repeat-post guard; 2026-12-06 v2.3 to v2.7 help guard and Standby; 2026-12-11 v2.8 Translate and v2.9 shadow AI." width="100%">
</picture>

Every change, dated and in mechanism language: [CHANGELOG](CHANGELOG.md). Synced weekly from
Axiom's own release notes.

## DOCUMENTATION

| Group | Pages |
| :--- | :--- |
| **Run** | [ARCHITECTURE](docs/ARCHITECTURE.md) · [OPERATIONS](docs/OPERATIONS.md) · [COMMANDS](docs/COMMANDS.md) |
| **Judge** | [GUARDS](docs/GUARDS.md) · [FALSE-POSITIVES](docs/FALSE-POSITIVES.md) · [SHADOW-AI](docs/SHADOW-AI.md) |
| **Act** | [ENFORCEMENT-LADDER](docs/ENFORCEMENT-LADDER.md) · [CASE-SYSTEM](docs/CASE-SYSTEM.md) |
| **Trust** | [THREAT-MODEL](docs/THREAT-MODEL.md) · [PRIVACY](docs/PRIVACY.md) · [GOVERNANCE](docs/GOVERNANCE.md) |
| **History** | [CHANGELOG](CHANGELOG.md) · [FAILURE-MODES](docs/FAILURE-MODES.md) · [v1 archive](docs/v1/README.md) |

## KEY

The diagrams never use colour alone. Every node also has a shape and a word.

| Shape | Word | Meaning |
| :--- | :--- | :--- |
| filled circle | PASS | nothing happens |
| diamond | HOLD | a human decides |
| filled square | ACT | Axiom takes an action |
| dashed outline | SHADOW | logs only, never acts |

Every diagram ships in dark and light, with a title, a description, measured contrast and a
plain-text twin. They are rendered from code: [scripts/render_diagrams.py](scripts/render_diagrams.py).

---

## CONTRIBUTING

Two lanes: ideas, wording, docs and false-positive reports in the open; anything about
detection in private. Read [CONTRIBUTING](.github/CONTRIBUTING.md) and [SECURITY](.github/SECURITY.md).

## LICENSE

See [LICENSE](LICENSE).
