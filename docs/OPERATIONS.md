# OPERATIONS

### Running v2

## KEEPING THE SOCKET UP

The gateway object holds the Discord socket. A scheduled check re-opens it if it has dropped.
The check does no other work, so if it fails, the cost is a gap in reading rather than a wrong
action.

## TIMED WORK

Expiries are handled by the gateway object's own alarm, not by a polling loop. v1's wipe queue and lease tick are gone ([archive](v1/OPERATIONS.md)).

## STATUS

A read-only status door reports the mode, whether the socket is connected and ready, and whether
Axiom is paused. It changes nothing.

## WHERE NOTES GO

Axiom's notes go to the operator's private alert desk, not the moderator channel. A case reaches
moderators only after a completed ban, by operator command ([CASE-SYSTEM](CASE-SYSTEM.md)).

## RELEASE NOTES

Every deployment produces one release note in the community's changelog channel. This repository
is synced from those notes weekly: see [CHANGELOG](../CHANGELOG.md).

## CONFIGURATION

What is configuration and what is code is a deliberate line:

| In code (changes need a redeploy) | In configuration |
| :--- | :--- |
| the mode: shadow or enforce | the earned-role standing read from the helper bot's config |
| the never-act set | |
| the refusal rules in `act()` | |
| the guard families | |

Switching between shadow and enforce is a redeploy the operator approves and announces to the
independent grader. The binding set is in [wrangler.toml.example](../wrangler.toml.example),
with every identifier placeholdered.

The v1 configuration is archived at [v1/CONFIGURATION](v1/CONFIGURATION.md).
