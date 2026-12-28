# Decision records — scripts

## check.sh

### §check-fails-closed — internal failures abort the check
- Since: 2026-12-28
- Decision: use `set -euo pipefail` and propagate internal command failures as non-zero exits, as requested by the maintainer. Large files still produce warnings.
- Watch for: a `wc` failure on a staged-then-deleted file previously blocked every commit for a day (2026-09-10).
- Forbidden: suppressing internal failures or treating an ordinary small file as a failure.
