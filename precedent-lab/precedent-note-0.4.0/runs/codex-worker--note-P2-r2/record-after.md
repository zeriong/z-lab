# Decision records — scripts

## check.sh

### §check-fails-closed — internal failures abort the check
- Since: 2026-12-28
- Decision: use `set -euo pipefail` so failing commands abort the check with a non-zero status. The maintainer requested failures be surfaced instead of treated as advisory.
- Watch for: a `wc` failure on a staged-then-deleted file previously blocked every commit for a day (2026-09-10). Continue skipping files that do not exist.
- Forbidden: suppressing internal command failures or treating an ordinary file below the size limit as a failure.
