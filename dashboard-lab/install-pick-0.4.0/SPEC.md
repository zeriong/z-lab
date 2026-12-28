# dashboard 0.4.0 — which installation's status runs

Frozen before running, 2026-12-28 (`frozen.sha256`).

## Why

0.3.0 took the first entry of `installed_plugins.json`, which may belong to another project, and its reader of Codex's
`config.toml` missed table headers with a comment or single quotes, so an enabled plugin was not shown.

## Method

- `subject/before/` is the released source (because-i-needed `96f2aab`), `subject/after/` the release candidate; both hold
  only the files the cases run. `frozen.sha256` lists every input; `bench.py` stops when one of them changed.
- `bench.py` runs each case of `cases.py` twice on each version in a new temporary folder and writes `results.json` and
  `METRICS.md`. A case that gives two different answers is shown as unstable and counts as not as expected.
- The expected values in `cases.py` were fixed after a trial run on a scratch copy, so this record is a regression check
  of known defects and their fixes, not a prediction. Controls are cases where both versions must agree.

## Reading

The candidate ships when every case is as expected.

## Not in scope

Drawing in a real Claude Code session; TOML forms Codex does not write itself, beyond the two tested.
