# Architecture

## System Intent

Make the public version useful for learning and validation while keeping all live order execution disabled.

## Main Components

- Fixture market data.
- Stub helper service endpoints.
- Policy gate evaluator.
- Execution lock design.
- Append-only journal.
- Reconciliation checklist.
- Read-only telemetry schema.

## Data Flow

Fixtures or read-only snapshots enter the policy evaluator, gate state determines whether the system remains stopped, journal entries record decisions, and reconciliation compares expected vs observed state.

## Trust Boundaries

- Local operator workspace.
- Sanitized public fixtures.
- Optional external APIs, which are disabled or stubbed in public examples.
- Telemetry and logs, which must never contain secrets.

## Failure Handling

- Prefer fail-closed behavior.
- Preserve append-only audit context for decisions.
- Use validation before mutation.
- Escalate ambiguous states to human review.

## Extension Points

- Add exchange-specific read-only adapters.
- Add additional risk rules.
- Add backtesting fixtures.
- Add formal policy tests.
- Add dashboard-only telemetry.

