# LLM Gateway Benchmark

Provider routing, failure fallback, request budget, and measured latency on labeled workloads.

## Run and verify

Use Python 3.10 or newer. From this folder run:

```powershell
python demo.py
```

The default run uses the Python standard library and synthetic data. It raises an error if a check fails.

## Verified demo output

```text
fast then fallback total fast_fixture 42
fast then fallback currency backup_fixture USD
fast then fallback status fast_fixture posted
fast then fallback: 2/3 correct, p95=0.004ms, fixture credits per correct answer=2.50
backup only total backup_fixture 42
backup only currency backup_fixture USD
backup only status backup_fixture pending
backup only: 3/3 correct, p95=0.001ms, fixture credits per correct answer=2.00
PASS: fallback, scoring, and budget enforcement; providers and costs are fixtures
```

## Scope

Both providers and credits are deterministic fixtures. Reported latency measures local code only. The p95 uses nearest rank over three cases.

## Publish

Follow [COPILOT_HANDOFF.md](COPILOT_HANDOFF.md).
