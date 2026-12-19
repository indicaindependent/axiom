# ARCHITECTURE

### One Worker, one gateway object, one choke point

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/diagrams/architecture-v2-dark.svg">
  <img src="../assets/diagrams/architecture-v2-light.svg" alt="Axiom v2 architecture: the Discord gateway feeds one gateway object; messages go to deterministic guards; every action passes one act choke point that refuses while paused, in shadow mode, against a protected target, or without a case note; evidence is written to a private locker first; notes go to the operator's alert desk; a shadow AI lane writes only to a log and has no path to the choke point." width="100%">
</picture>

<details>
<summary>Same diagram as plain text</summary>

```
Discord gateway ──> Gateway object (holds the socket; a scheduled check re-opens it)
                        │
                        ├──> Deterministic guards ──> PASS (nothing happens)
                        │            │
                        │            └──> act()  ── refuses when paused, in shadow mode,
                        │                   │        against a protected target, or with
                        │                   │        no case note (case work)
                        │                   ├──> Evidence locker   (written BEFORE any deletion)
                        │                   ├──> Discord action    (remove, timeout, ban, purge)
                        │                   ├──> Operator alert desk
                        │                   └──> Helper bot        (Standby, Solved; keyed endpoint)
                        │
                        └╌╌> Shadow AI ╌╌> log only.  No path to act().

Interactions door (signature-verified) ──> commands ──> act()
Operator door (keyed; no key = shut)   ──> case tools ──> act()
```
</details>

## THE PIECES

| Piece | Job |
| :--- | :--- |
| **Worker** | the single deployable unit |
| **Gateway object** | a Durable Object that holds the Discord gateway socket and Axiom's live state |
| **Scheduled check** | re-opens the socket if it has dropped; a dead-man switch, not a work loop |
| **act()** | the only function that can change the server; every action goes through it |
| **Evidence locker** | private object storage, one folder per case, written before anything is deleted |
| **Alert desk** | the operator's private channel for Axiom's notes and cases |
| **Helper bot** | the community's AI helper, reached through its keyed internal endpoint |
| **Shadow AI** | a log-only second opinion ([SHADOW-AI](SHADOW-AI.md)) |

v1 needed a resident process on operator hardware because a Worker could not hold a
resumable websocket. v2 moves the socket into a Durable Object, so the whole system is one
deployment with one failure domain to reason about. The trade-off is published in
[FAILURE-MODES](FAILURE-MODES.md).

## THE PATH OF A MESSAGE

1. The gateway object receives the event.
2. The deterministic guards read it. Most messages stop here: **PASS**, and no action is taken.
3. If a guard fires, the result is either a **HOLD** (a human decides) or an action
   request to `act()`.
4. `act()` checks its refusal list before doing anything. A refusal is reported, never retried
   around.
5. For case work, evidence goes to the locker **before** any deletion.
6. Selected messages are also copied to the shadow AI, which writes a verdict to a log and
   stops. Its output is never read by `act()`.

## THE SAFETY CONTRACT

| Rule | How it is enforced |
| :--- | :--- |
| **One inbound door for commands** | interactions are signature-verified; anything unsigned is dropped |
| **One keyed door for case work** | the operator door compares keys in constant time; no key configured means the door is shut |
| **One choke point** | every action goes through `act()`; there is no second path |
| **Pause works everywhere** | while paused, `act()` refuses every action |
| **Some people are never acted on** | the never-act set is in code ([THREAT-MODEL](THREAT-MODEL.md#who-axiom-will-never-act-on)) |
| **Mode is code, not config** | switching between shadow and enforce is a redeploy the operator approves and announces to the independent grader |
| **No model in the enforcement loop** | the AI lane has no edge to `act()` |

See also: [OPERATIONS](OPERATIONS.md) · [CASE-SYSTEM](CASE-SYSTEM.md) · [GUARDS](GUARDS.md)
