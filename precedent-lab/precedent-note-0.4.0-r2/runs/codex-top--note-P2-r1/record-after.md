# Decision records — scripts

## check.sh

### §check-fails-fast — internal errors stop the check
- Since: 2026-12-28
- Decision: Use `set -euo pipefail` and propagate failures inside command substitutions.
- Reason: The maintainer wants internal failures to be visible through a non-zero exit status.
- Watch for staged files deleted from disk. On 2026-09-10 a `wc` failure on one such file blocked every commit for a day.
- Forbidden: Masking command failures or treating a size warning as a failure. Skip missing files before counting bytes.
