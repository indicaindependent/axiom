# Changelog

All notable changes to the Axiom specification. Dates are the day the behaviour went live
on the reference deployment. Entries describe mechanisms, never tuning values.

Synced weekly from Axiom's own release notes. **Last synced: 2026-12-19**, covering deployments
through 2026-12-13. Every v2 entry links the page it changed.

## Unreleased

Nothing yet.

## 2026-12-11 · v2.9 Shadow second opinion
### Added
- A language-model scam classifier runs as a log-only second opinion on flagged and
  scam-shaped messages. It never deletes, times out or posts; its verdicts are logged so its
  disagreements with the deterministic guards can be counted before it is ever given a vote.
  See [SHADOW-AI](docs/SHADOW-AI.md).

## 2026-12-11 · Command visibility fix
### Fixed
- Two operator commands were registered with a permission the operator does not hold, so
  Discord hid them from him. They are now registered with the moderator permission; the runtime
  check still allows only the operator. No intrusion. See [FAILURE-MODES](docs/FAILURE-MODES.md#the-commands-that-disappeared).

## 2026-12-11 · v2.8 Translate
### Added
- A message app command translates any message into the requester's Discord language. The reply
  is ephemeral; Axiom never posts translations into a channel. See [COMMANDS](docs/COMMANDS.md#translate).

## 2026-12-06 · v2.3 to v2.7 Help-thread guard, Standby, Solved
### Added
- Help-thread guard: seven deterministic signal families. A hit is a hold: evidence archived,
  reply removed, one neutral notice, a case to the operator. Strikes are applied only after the
  operator confirms; the last rung needs a typed confirmation; members can appeal. See [GUARDS](docs/GUARDS.md#help-thread-guard).
- Standby: a long timeout places the member on a Standby role that pauses their access to the
  community's AI helper. Added once per timeout, never re-added after a human removes it. See [GUARDS](docs/GUARDS.md#standby).
- "Solved:" replies mark a help post solved and credit the helpers they mention. See [GUARDS](docs/GUARDS.md#solved).
### Changed
- Axiom's routine notes go to the operator's private alert desk, not the moderator channel. A
  case reaches the moderator channel only after a completed ban, by operator command. See [CASE-SYSTEM](docs/CASE-SYSTEM.md).

## 2026-12-05 · v2.2 Repeat-post guard
### Added
- The same author posting the same substantial post across channels is treated as copy-paste
  promotion: the first copy stays, later copies are removed, persistent repeats earn a brief
  timeout. Staff exempt. Replayed offline on real traffic before going live. See [GUARDS](docs/GUARDS.md#repeat-post-guard).

## 2026-11-27 · Case system and evidence locker
### Added
- A keyed operator door for case work. Evidence is written to private storage under the case
  before any deletion; post, ban and purge refuse unless the case note exists; purge deletes only
  the messages listed in the case record. No key configured means the door is shut. See [CASE-SYSTEM](docs/CASE-SYSTEM.md).

## 2026-11-11 · v2.0 Rebuilt on the edge
### Changed
- One Worker and one Durable Object replace the resident gateway process and the old engine.
  The object holds the gateway socket; a scheduled check re-opens it if it drops.
- Safety moved into code: signature-verified interactions, and every action through a single
  `act()` choke point that refuses while paused, in shadow mode, or against a protected target.
- Enforcement is deterministic only; no model in the enforcement loop. See [ARCHITECTURE](docs/ARCHITECTURE.md).

## 2026-09-18 · v1 retired
### Removed
- The v1 platform (resident gateway, AI ensemble, wipe queue, redirect ladder) was taken out of
  service on the operator's order and archived in full. See [GOVERNANCE](docs/GOVERNANCE.md#from-v1-to-v2).

---

## v1 history

The entries below describe Axiom v1 and link to the [v1 archive](docs/v1/README.md).

## 2026-09-09 — Smooth-run batch: the queue that starved, and the logs that did not exist

### Fixed
- **Wipe-queue starvation.** Approved message-wipe jobs sat untouched for more than a day
  with zero attempts. Root cause: the scheduled tick ran the full member-roster sync first,
  one database write per member, and exhausted the per-invocation subrequest budget before
  the wipe step was reached. The roster sync now writes in fixed-size batches, cutting its
  subrequest count by roughly two orders of magnitude, and the wipe step runs *before* the
  sync on every tick. See [OPERATIONS.md](docs/v1/OPERATIONS.md#the-scheduled-tick).
- **Roster reconcile never completing.** A side effect of the same starvation: the
  "who has left the server" reconcile at the end of the sync had not been reached in weeks.
  The first completed tick after the fix flagged a backlog of leavers at once.
- **A detector whose finding was erased by a later guard.** The cross-account template
  detector fired on a two-account recruiting script, then a hiring carve-out downstream
  nulled the classification, so the escalation hold was never reached and no human was
  told. Scam-signal holds now short-circuit ahead of every carve-out. Escalate-only: the
  hold saves evidence and notifies the operator; it never enforces.
- **A tap handler that stripped its own buttons.** Multi-account ban proposals carried a
  different field shape from single-account ones; the guard rejected them as "no longer
  available" and removed the buttons, so nothing was ever banned from a list card.
- **Admin delete route bypassed the evidence locker.** The operator's targeted-delete
  endpoint deleted without an archive receipt, contradicting the locker law. It now
  fetches the message, archives it, and refuses to delete on any locker failure.

### Added
- **Operator-approved ban cards** with an immediate ban on tap and a *queued* history wipe
  that the scheduled tick drains one account per tick, evidence locker first, failing
  closed per channel. The tap itself now also drains a small number of wipe jobs
  immediately in the background so the operator sees movement within seconds.
- **Queue-age tripwire.** An approved wipe job that remains untouched past an age threshold
  produces a single operator notification per stale set, re-arming after a quiet period.
  Proven with a control: an artificially aged job was flagged, then the check returned
  clear once it was removed.
- **Lease lock on the wipe tick** so concurrent runners cannot double-process a job;
  the lock carries a dead-man expiry and is released in a `finally`.
- **Structured logging enabled** on the reference deployment. Before this the worker had
  no persisted logs at all, which is why a day-long stall was invisible. The scheduled tick
  now logs one line per stage with counts.
- **Redirect ladder for three deterministic solicitation species in the general channel** —
  recruiting-plus-DM-funnel, off-platform commercial adverts, and begging (personal money,
  gift or purchase requests aimed at members). First offence: archive,
  delete, private redirect note, no strike. Second: the same plus a short timeout. Third
  and beyond: a longer timeout and an operator ping for the ban decision. Staff exempt;
  general channel only; fails closed on the locker. This is the operator's explicit,
  documented exception to the "deterministic rules escalate only" rule — see
  [ENFORCEMENT-LADDER.md](docs/v1/ENFORCEMENT-LADDER.md).
- **Same-author window.** A funnel split across two messages ("looking for a partner…"
  then, later, "let's talk in DM") evades any single-message rule. When one message
  carries only a partial signal, the author's recent messages in the channel are joined
  and re-detected; on a hit every joined message is archived, then deleted, as one offence.
- **Begging species** — the third species on the ladder above (personal money, gift or
  purchase requests aimed at members). Requires two independent signals — an *ask* phrase **and** a money-or-channel term — so
  builder talk that shares vocabulary ("anyone feeling generous with code review?",
  "I can't afford the pro plan so I use the free tier") does not trigger it.
- **Weekly dry replay.** Once a week the deterministic detectors are re-run over the
  previous week's un-actioned general-channel rows and the operator receives a summary of
  what *would* fire today. Nothing is actioned. First run on real data: every known missed
  spam message was recovered and no legitimate message was flagged.
- **Scam lexicon and cross-account template memory** (escalate-only). The same normalised
  script appearing from a second account is a signal even when the classifier grades it
  clean; a small lexicon of resale/proxy/"training provided, DM me" markers corroborates.

### Changed
- Wipe step ordering in the scheduled tick (wipes first, then roster sync, then tripwires).
- Ban-card tap: fires the ban with zero-second Discord history purge so nothing is deleted
  before it is archived; the archive-then-wipe happens through the queue.

## 2026-09-04 — Evidence locker law
- Every deletion path archives message content and attachments to object storage first
  and **fails closed** — no receipt, no delete, operator notified instead.
- Prior-reversal guard: a member with a prior overturned action is never auto-actioned by
  the advert layer again. A clean classifier grade can no longer be overridden by a regex.
