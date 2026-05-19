# Upbit Safe Automation Lab

A safety-first crypto automation research lab, not a live trading bot.

## What This Project Is

This repo defines a public-safe research architecture for crypto automation with offline fixtures, read-only telemetry, reconciliation, execution locks, append-only journals, and explicit stop gates.

## Why It Exists

Trading automation can cause real financial harm. Public OSS should teach safety, observability, and offline validation before any real execution is considered.

## Who It Helps

Developers studying exchange automation, safety reviewers, researchers, and builders who need controlled experiments rather than live bots.

## Problem It Solves

It solves the dangerous pattern of shipping live trading scripts without stop states, journals, reconciliation, or human review.

## Core Architecture

The lab uses n8n orchestration, a helper service with stub endpoints, offline fixtures, read-only account telemetry, STOP/HUMAN_REVIEW/CATASTROPHIC gates, lock files, and append-only journals.

See [`ARCHITECTURE.md`](ARCHITECTURE.md) and [`diagrams/pipeline.md`](diagrams/pipeline.md) for the full system view.

## Safety Model

Default mode is offline/read-only. STOP is the default state. HUMAN_REVIEW is required for ambiguity. CATASTROPHIC gate blocks operation when invariants fail. No live order execution code is included.

## Install and Setup

```bash
git clone https://github.com/ziemaziema-center/upbit-safe-automation-lab.git
cd upbit-safe-automation-lab
cp .env.example .env
```

Then keep fake values until you have reviewed [`SECURITY.md`](SECURITY.md) and the relevant quickstart.

## Example Usage

Use `examples/offline_fixture.json` and `docs/gate_model.md` to test gate outcomes. Stub endpoints under `examples/stub_endpoints.md` are documentation only.

## Production Ready vs Experimental

Production-ready:

- Documentation structure, safety model, and validation-first workflow.
- Sanitized examples and fixtures that are safe to publish.
- Issue and pull request templates for public collaboration.

Experimental:

- Any live connector, publisher, trading, or messaging integration.
- Any automation that depends on private credentials, private endpoints, or account-specific business rules.

## Screenshots and Diagrams

- Add screenshots under `docs/screenshots/` after public redaction.
- Start with the Mermaid diagrams in `diagrams/`.

## Roadmap

The first milestone is a fully reproducible local demo. Later milestones add optional integrations, richer fixtures, and community-maintained adapters.

## Contributing

Read [`CONTRIBUTING.md`](CONTRIBUTING.md), open an issue before large changes, and include validation evidence in every pull request.

## Disclaimer

This is not financial advice and not a live trading bot. Public examples are offline/read-only and must not be modified into autonomous live trading without independent security, legal, and risk review.

