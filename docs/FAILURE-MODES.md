# FAILURE MODES

### What can go wrong in v2, and one thing that did

## KNOWN FAILURE MODES

| Failure | What happens | Why it is safe |
| :--- | :--- | :--- |
| **The socket drops** | Axiom stops reading | the scheduled check re-opens it; a gap in reading, never a wrong action |
| **Axiom is paused** | nothing is acted on | `act()` refuses everything until a controller presses play |
| **A case note is missing** | the action is refused | evidence-first is enforced, not hoped for |
| **A purge names a stray message** | refused | purge deletes only what the case record lists |
| **The operator key is missing** | the operator door is shut | no key means no door, not an open one |
| **The shadow AI fails** | nothing changes | it has no vote, so its failure costs only data |
| **A bad deploy** | it affects the whole system | pause, shadow mode, and operator-approved mode changes |

## THE COMMANDS THAT DISAPPEARED

**2026-12-11. It looked like sabotage. It was a permission default.**

The operator could no longer see two of his own commands. A missing operator control is
alarming, so the first question was whether someone had interfered.

**What happened.** Discord shows a command only to members who hold the permission it is
registered with. Those two commands had been registered with a permission the operator does not
hold, so Discord hid them from him. Axiom's own runtime check, which allows only the operator,
was working correctly the whole time.

**The fix.** The commands are now registered with the moderator permission, so the operator can
see them, and the runtime check still allows only the operator to run them.

**The check.** The server's audit log was read. There was no intrusion.

**The lesson.** Who can see a command and who can run it are two separate checks. Treat
visibility as presentation, never as security.

## V1

The two v1 failures, including the health check that hid a dead process and the outage that left
messages permanently unjudged, are still published in full at
[v1/FAILURE-MODES](v1/FAILURE-MODES.md). They are the reason v2 is built the way it is.
