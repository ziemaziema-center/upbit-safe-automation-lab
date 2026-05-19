# Design Tradeoffs

## Why This Shape

This exists because finance automation examples are too often written like harmless scripts even when they point at irreversible systems.

## Decisions That Were Intentional

- Prefer plain files over hidden state so a reviewer can inspect the operating model.
- Prefer fixture paths before live integrations so a new contributor can reproduce behavior safely.
- Prefer explicit human approval for risky actions over pretending automation can infer intent.

## What Was Intentionally Avoided

Live trading code, order endpoint examples, strategy promises, and anything that makes the public repo feel like a bot to run with real money.

## Why Simpler Alternatives Were Not Enough

A README-only approach explains intent but does not create a repeatable operating loop. A script-only approach can validate structure but cannot capture judgment. The current shape keeps docs, examples, and validation close together because the failure modes usually happen between those layers.

## What Still Feels Messy

Read-only telemetry still needs care. Balances, order history, and account identifiers can be sensitive. Mock execution must be labeled clearly or people mistake it for a trading recommendation.

## Where the Architecture May Break

The safety model breaks if STOP stops being the default, if reconciliation is optional, or if journal entries can be edited after the fact.

## Scalability Concerns

The first scaling problem is not traffic. It is consistency. As more examples and adapters are added, each one must preserve the same safety boundary, fixture discipline, and validation expectation. Without that, the repo becomes a pile of special cases.

## Human Approval Still Required

Humans still own capital allocation, risk decisions, legal review, exchange terms review, and any movement from fixture research to real systems.

