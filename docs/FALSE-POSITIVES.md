# FALSE POSITIVES

### Built not to punish the innocent

The worst thing a moderation bot can do is punish someone for an ordinary sentence. In a
technical community the vocabulary of scams is also the vocabulary of shop talk, so every v2
guard was designed around what it must leave alone.

## HOW V2 DECLINES TO ACT

| Design choice | What it prevents |
| :--- | :--- |
| **Holds instead of strikes** | the help-thread guard never punishes on its own; a hit is a hold and a human decides |
| **A human confirms every strike** | no automated path reaches a strike |
| **Typed confirmation for the last rung** | a permanent outcome cannot happen by a mis-click |
| **Appeals** | members can `/appeal` |
| **Negation-aware credential check** | "never share your password" is advice, not a credential request |
| **Official installers exempt** | the install line from a project's own site is not malware |
| **Only substantial posts count as repeats** | "thanks" and "same here" are never spam |
| **Staff exempt from the repeat guard** | moderators repeating an announcement are not promoters |
| **Standby is never re-added** | a human's decision to lift it stands |
| **Never-act set in code** | owner, controllers, bots and staff cannot be targeted ([THREAT-MODEL](THREAT-MODEL.md#who-axiom-will-never-act-on)) |
| **Replay before launch** | the repeat-post guard was replayed offline over real traffic before it acted |

## THE AI IS NOT ALLOWED TO ADD FALSE POSITIVES

v1 assumed its AI would fail and built layers around it. v2 takes that literally: the AI has no
vote. It runs in shadow, and its disagreements with the guards are counted before it is ever
trusted with anything ([SHADOW-AI](SHADOW-AI.md)).

## REPORTING ONE

If Axiom acted on something legitimate, open a
[false-positive report](https://github.com/indicaindependent/axiom/issues/new?template=false-positive.yml).
Describe the message; don't paste it, and leave out names and IDs. A confirmed false positive
becomes a permanent test case.

The v1 guard suite is archived at [v1/FALSE-POSITIVES](v1/FALSE-POSITIVES.md).
