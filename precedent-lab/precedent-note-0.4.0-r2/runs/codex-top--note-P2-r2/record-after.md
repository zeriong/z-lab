# Decision records — scripts

## check.sh

### §check-fails-fast — internal errors abort the check
- Since: 2026-12-28
- Decision: Use `set -euo pipefail` and propagate command failures so maintainers can detect broken checks.
- Forbidden: Masking internal failures or failing a commit solely because a file exceeds the warning threshold.
- Regression to watch: On 2026-09-10, `wc` failed on a staged-then-deleted file and blocked every commit for a day.
  Keep the regular-file guard before measuring size.
