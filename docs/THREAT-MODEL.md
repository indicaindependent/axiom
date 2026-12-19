# THREAT MODEL

## IN SCOPE

- scams and promotion in channels and help threads
- copy-paste promotion across channels
- solicitation that moves members into private messages
- malware and credential theft disguised as help

## OUT OF SCOPE

- anything Axiom cannot see, including private messages between members

## WHO AXIOM WILL NEVER ACT ON

Hard-coded, not configured:

- the server owner
- the two controllers
- bots
- anyone holding a staff permission
- staff-named roles

A member's earned-role standing is read from the helper bot's configuration and used by the
guards (for example, links from members who have not yet earned a role).

## ATTACK SURFACE

| Door | Protection |
| :--- | :--- |
| interactions | signature-verified; unsigned requests are dropped |
| operator door | keyed, compared in constant time; no key configured means shut |
| status door | read-only |
| helper bot | reached through its keyed internal endpoint, so Axiom needs no extra server permission |

## ACKNOWLEDGED TRADE-OFFS

- **One deployment, one failure domain.** Simpler to reason about than v1's split, but a bad
  deploy affects everything. Mitigated by the pause flag, shadow mode and operator-approved mode
  changes.
- **Deterministic rules can be studied.** That is why the calibration is not published.
- **Holds cost a human's time.** Chosen deliberately over automatic strikes.

## WHAT IS NOT PUBLISHED

Thresholds, windows, trigger counts, timeout lengths, patterns, model identifiers, prompts,
schedules and every real identifier.

The v1 threat model and trust tiers are archived at [v1/THREAT-MODEL](v1/THREAT-MODEL.md) and
[v1/TRUST-TIERS](v1/TRUST-TIERS.md).
