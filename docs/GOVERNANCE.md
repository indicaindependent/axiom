# GOVERNANCE

### Dated, attributed, operator-approved

## THE PRACTICE

Every behaviour change is a dated decision, attributed to the person who approved it, and
recorded in the [CHANGELOG](../CHANGELOG.md) in mechanism language. Changes are forward-only:
past decisions stay judged by the policy in force when they were made.

What needs a record:

- any new guard, or any change to what a guard does
- any change to the mode (shadow or enforce)
- any change to the never-act set or to `act()`'s refusal rules
- any change in what the AI is allowed to do

Mode changes are redeploys the operator approves and announces to the independent grader.

## FROM V1 TO V2

On **2026-09-18**, on the operator's order, Axiom v1 was taken out of service: the resident
gateway process, its scheduled jobs, the AI ensemble and the redirect ladder. It was archived in
full rather than deleted ([v1 archive](v1/README.md)).

On **2026-11-11**, Axiom was rebuilt from scratch as v2: one Worker and one Durable Object, with
safety moved into code and no model in the enforcement loop. Each version since has been added
as a dated, operator-approved decision ([CHANGELOG](../CHANGELOG.md)).

Publishing the retirement is deliberate. A reset that is hidden teaches readers to distrust the
rest of the history.

## CONTRIBUTIONS

Community changes follow the same rules: see [CONTRIBUTING](../.github/CONTRIBUTING.md).

The v1 governance page is archived at [v1/GOVERNANCE](v1/GOVERNANCE.md).
