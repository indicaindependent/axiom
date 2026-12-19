# Axiom v1 archive

> [!WARNING]
> **Everything in this folder describes Axiom v1, which was retired on 2026-09-18.** It is kept
> unchanged, as published, so the history stays honest. For the system running today, start at
> the [README](../../README.md). Why v1 was retired and what replaced it: [GOVERNANCE](../GOVERNANCE.md#from-v1-to-v2).

| Page | What it described | In v2 |
| :--- | :--- | :--- |
| [ARCHITECTURE](ARCHITECTURE.md) | resident gateway process, engine worker, two databases | replaced: [ARCHITECTURE](../ARCHITECTURE.md) |
| [PIPELINE](PIPELINE.md) | harvest, judge, evidence, act, and backfill | replaced: [ARCHITECTURE](../ARCHITECTURE.md#the-path-of-a-message) |
| [CLASSIFICATION](CLASSIFICATION.md) | the model ensemble and verdict taxonomy | replaced: [GUARDS](../GUARDS.md) and [SHADOW-AI](../SHADOW-AI.md) |
| [FALSE-POSITIVES](FALSE-POSITIVES.md) | the v1 guard suite and conjunction gating | replaced: [FALSE-POSITIVES](../FALSE-POSITIVES.md) |
| [FAILURE-MODES](FAILURE-MODES.md) | two real v1 failures, published in full | still worth reading; v2 failures: [FAILURE-MODES](../FAILURE-MODES.md) |
| [ENFORCEMENT-LADDER](ENFORCEMENT-LADDER.md) | the redirect ladder for three solicitation species | retired with v1: [ENFORCEMENT-LADDER](../ENFORCEMENT-LADDER.md) |
| [OPERATIONS](OPERATIONS.md) | scheduled tick, wipe queue, lease lock | replaced: [OPERATIONS](../OPERATIONS.md) |
| [COMMANDS](COMMANDS.md) | the v1 command surface | replaced: [COMMANDS](../COMMANDS.md) |
| [CONFIGURATION](CONFIGURATION.md) | operator-tunable behaviour | replaced: [OPERATIONS](../OPERATIONS.md#configuration) |
| [TRUST-TIERS](TRUST-TIERS.md) | authority from Discord permission bits | replaced: [THREAT-MODEL](../THREAT-MODEL.md#who-axiom-will-never-act-on) |
| [THREAT-MODEL](THREAT-MODEL.md) | v1 scope and trade-offs | replaced: [THREAT-MODEL](../THREAT-MODEL.md) |
| [PRIVACY](PRIVACY.md) | v1 retention | replaced: [PRIVACY](../PRIVACY.md) |
| [GOVERNANCE](GOVERNANCE.md) | dated, attributed, forward-only policy | carried forward: [GOVERNANCE](../GOVERNANCE.md) |
| [SCANNER](SCANNER.md) | the companion web-security scanner | v1 component, not part of v2 |
| [RESEARCH-GATEWAY](RESEARCH-GATEWAY.md) | the corpus and research API | v1 design, not part of v2 |
| [wrangler.toml.example](wrangler.toml.example) | the v1 configuration shape for all three services | replaced: [wrangler.toml.example](../../wrangler.toml.example) |

The v1 diagrams live in [assets/diagrams/v1](../../assets/diagrams/v1).
