# Validation

Tests should prove that default state is STOP, missing reconciliation triggers HUMAN_REVIEW, invariant failure triggers CATASTROPHIC, and no fixture can create a live order payload.

## Repo-specific Demo Validation

Run:

```bash
python demo_gate_evaluator.py
```

This is the repo-specific fixture path. It is intentionally local-only.

