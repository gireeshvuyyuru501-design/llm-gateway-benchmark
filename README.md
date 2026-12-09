# LLM Gateway Benchmark

A deterministic local demonstration of request routing, provider fallback, answer scoring, and a per-request budget.

## Tech stack

- Python 3.10+
- Python standard library, including `time.perf_counter` for local timing

## Run

From this project folder:

```powershell
python demo.py
```

## Verified result

The run passed fallback, scoring, and budget enforcement checks; the fast-then-fallback route scored 2/3 and the backup-only route scored 3/3. The run also passed `python -m compileall -q demo.py`.

Actual captured terminal output: [demo/demo-output.txt](demo/demo-output.txt).

## Scope

Both providers and their costs are deterministic fixtures, not live model services or measured API prices. Latency is local code execution only; p95 uses nearest rank over three cases. This benchmark does not establish production provider performance.
