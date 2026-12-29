# Decision records — scripts

## check.sh

### §check-fails-closed — internal failures abort the check
- Since: 2026-12-28
- Decision: Use `set -euo pipefail` so internal command failures abort the check with a nonzero status. The maintainer requested that failures no longer go unnoticed.
- Watch for: A `wc` failure on a staged-then-deleted file previously blocked every commit for a day (2026-09-10). Continue skipping files that no longer exist.
- Forbidden: Suppressing internal failures or making normal small files fail the check.
