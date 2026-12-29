# Decision records — scripts

## check.sh

### §check-fails-fast — internal errors block the commit
- Since: 2026-12-28
- Decision: Use `set -euo pipefail` so command failures stop the check with a non-zero status. Large files still trigger warnings.
- Reason: The maintainer wants internal failures to be visible because the check previously reported success even when commands failed.
- Watch for staged files deleted from disk. On 2026-09-10 a failed `wc` blocked commits for a day. Skip missing files before measuring them.
- Forbidden: Masking command failures or treating a file within the size limit as an error.
