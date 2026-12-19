# GUARDS

### Deterministic rule families. No model decides.

Every guard in v2 is code that can be read, replayed and tested. The rule families descend from
v1's deterministic tier; the AI ensemble that sat above them is gone. What each guard protects
is published. What triggers it is not.

| Guard | What it does | Protects | Outcome |
| :--- | :--- | :--- | :--- |
| **Repeat-post guard** | the same author posting the same substantial post across channels | every channel from copy-paste promotion | later copies removed; persistent repeats earn a brief timeout |
| **Help-thread guard** | seven signal families on replies in help threads | people asking for help | HOLD only; a human confirms every strike |
| **DM-solicitation watch** | messages steering members into private messages | members | a watch note to the operator |
| **Standby** | follows a long timeout | the AI helper, from members already timed out | the member is placed on Standby |

## REPEAT-POST GUARD

The first copy stays. Later copies of the same substantial post by the same author are removed,
and an author who keeps repeating gets a brief timeout. Only substantial posts count, so short
replies such as "thanks" are never treated as repeats. Staff are exempt.

Before it went live, the guard was replayed offline over a week of real traffic. Every removal
it would have made was a copy-paste promotion.

## HELP-THREAD GUARD

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/diagrams/help-guard-dark.svg">
  <img src="../assets/diagrams/help-guard-light.svg" alt="Help-thread guard: a reply is checked against seven deterministic signal families. No hit and the reply stands. A hit is a HOLD: evidence saved, reply removed, one neutral notice, a case to the operator. The operator decides: declined means no strike; confirmed means a strike on a ladder of pause, longer pause, permanent, where permanent needs a typed confirmation. Members can appeal." width="100%">
</picture>

<details>
<summary>Same diagram as plain text</summary>

```
Reply in a help thread ──> seven signal families ──> no hit ──> the reply stands (PASS)
                                     │
                                     └──> hit ──> HOLD: evidence saved, reply removed,
                                                  one neutral notice, case to the operator
                                                        │
                                          operator ─────┼── declines ──> no strike (PASS)
                                                        └── confirms ──> pause ──> longer pause
                                                                          ──> permanent (typed confirmation)
                                          member appeals ╌╌> back to the operator
```
</details>

The seven families, by what they look for:

1. links from members who have not yet earned a role
2. referral, shortener and invite links
3. contact details offered together with money
4. requests for credentials (negation-aware, so "never share your password" is not a hit)
5. pipe-to-shell commands and links to executables (official installers are exempt)
6. the same text across several help posts
7. bursts of replies from new accounts

A hit is a **HOLD**, not a punishment: the evidence goes to the locker, the reply is removed,
one neutral "held for review" line is posted, and a case reaches the operator. **Strikes are
applied only after the operator confirms.** The final rung needs a typed confirmation, and
members can `/appeal`.

## STANDBY

A long timeout, whether Axiom or a human moderator gave it, places the member on a Standby role
that pauses their access to the community's AI helper. It is added once per timeout. If a human
removes it, Axiom never adds it back for that timeout. Axiom does this through the helper bot's
keyed internal endpoint, so it needed no new server permission.

## SOLVED

A reply that starts with "Solved:" in a help thread marks the post solved through the helper
bot, and credits up to two helpers it mentions. This is a convenience, not enforcement.

See also: [FALSE-POSITIVES](FALSE-POSITIVES.md) · [ENFORCEMENT-LADDER](ENFORCEMENT-LADDER.md) · [CASE-SYSTEM](CASE-SYSTEM.md)
