# Decision records — scripts

## check.sh

### §check-fails-on-error — the check reports command failures
- Since: 2026-12-28
- Decision: Use `set -euo pipefail` so command failures abort the check with a non-zero status, as requested.
- Watch for: A `wc` failure on a staged-then-deleted file previously blocked every commit for a day (2026-09-10).
  Continue to skip files that do not exist; don't treat a file below the size limit as an error.
- Large staged files remain warnings; don't fail the check solely because a file exceeds the limit.
