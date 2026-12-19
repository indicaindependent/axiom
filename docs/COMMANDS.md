# COMMANDS

### The v2 command surface

| Command | Who | What it does |
| :--- | :--- | :--- |
| **pause** / **play** | the two controllers | stop or resume every action; while paused, `act()` refuses everything |
| **helpcase** | the operator | work a help-thread case |
| **present-case** | the operator | post a completed ban case to the moderator channel |
| **action**, **confirm**, **case** | the operator | case work through the [CASE-SYSTEM](CASE-SYSTEM.md) |
| **appeal** | any member | appeal a help-thread strike |
| **Translate** | any member | a message app command (below) |

## VISIBILITY AND PERMISSION ARE TWO DIFFERENT CHECKS

Discord decides who can **see** a command from the permission it is registered with. Axiom
decides who can **run** it at runtime. Two operator commands are now registered with the moderator
permission so the operator can see them, and the runtime check still allows only the operator.
How this was learned: [FAILURE-MODES](FAILURE-MODES.md#the-commands-that-disappeared).

## TRANSLATE

Right-click a message, choose **Apps**, then **Translate**. Axiom translates it into the
language your Discord client is set to.

- The reply is **ephemeral**: only you see it.
- Axiom **never** posts translations into a channel.

The v1 command surface is archived at [v1/COMMANDS](v1/COMMANDS.md).
