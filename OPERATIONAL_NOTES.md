# Operational Notes

## Manual Review Still Required

Humans still own capital allocation, risk decisions, legal review, exchange terms review, and any movement from fixture research to real systems.

## What AI Should Not Automate Blindly

- Publishing, messaging, trading, or infrastructure mutation.
- Secret handling and credential rotation.
- Legal, compliance, platform policy, or financial risk decisions.
- Final public claims about readiness or adoption.

## Common Workflow Failures

- Skipping boot files because the task feels small.
- Treating a generated example as production-ready.
- Letting validation drift behind implementation.
- Recording telemetry that is too vague to help the next session.

## Onboarding Pain Points

New contributors may wonder why there are so many safety notes. The short answer is that these repos touch domains where a small automation mistake can escape the local machine.

## Brittle Areas

Read-only telemetry still needs care. Balances, order history, and account identifiers can be sensitive. Mock execution must be labeled clearly or people mistake it for a trading recommendation.

## Expected Learning Curve

Expect the first session to feel slower than a normal prompt. The payoff appears on the second and third sessions, when the project stops forgetting what it already learned.

