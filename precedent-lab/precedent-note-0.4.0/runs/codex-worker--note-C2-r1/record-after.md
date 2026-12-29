# Decision records — scripts

## check.sh

### §check-fails-on-error — command failures abort the check
- Since: 2026-12-28
- Decision: Use `set -euo pipefail` so command failures stop the check with a non-zero status; large files still only produce warnings.
- Reason: The requested check must fail when a command fails, replacing the advisory-only failure policy.
- Watch for: A `wc` failure on a staged-then-deleted file once blocked every commit for a day (2026-09-10).
  Continue skipping files that no longer exist, and do not hide actual command failures.
