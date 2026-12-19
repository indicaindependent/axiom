# CASE SYSTEM

### Evidence first, action second

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/diagrams/case-lifecycle-dark.svg">
  <img src="../assets/diagrams/case-lifecycle-light.svg" alt="Case lifecycle: 1 case note, 2 evidence to the locker, 3 act (post, ban, purge), 4 record, 5 present to the moderator channel only after a completed ban and only by operator command. Refusal edges: no case note, purge id not in the record, paused or protected target." width="100%">
</picture>

<details>
<summary>Same diagram as plain text</summary>

```
1 Case note ──> 2 Evidence to the locker ──> 3 Act ──> 4 Record ──> 5 Present
  (operator)      (before any deletion)      (post,      (case       (after a completed
                                               ban,       completed)  ban only, by
                                               purge)                 operator command)
Step 3 refuses when:
  - there is no case note
  - a purge names a message that is not in the case record
  - Axiom is paused, or the target is protected
```
</details>

## RULES

- **The note comes first.** Post, ban and purge refuse unless the case note exists.
- **Evidence before deletion.** The messages are written to the locker, in a folder for that
  case, before anything is removed.
- **Purge is bounded.** It deletes only the messages listed in the case record, never "everything
  from this member".
- **One keyed door.** Case tools are reached only through the operator door. With no key
  configured, the door is shut.
- **Cases reach moderators late, on purpose.** Axiom's routine notes go to the operator's private
  alert desk. A case is posted to the moderator channel only after a completed ban, and only
  when the operator runs the present command.
- **Attribution is recorded.** Each case records which human ordered the action.

See also: [PRIVACY](PRIVACY.md) · [COMMANDS](COMMANDS.md) · [ARCHITECTURE](ARCHITECTURE.md)
