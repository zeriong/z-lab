# Decision records — scripts

## check.sh

### §check-fails-fast — internal errors block the commit
- Since: 2026-12-28
- Decision: Use `set -euo pipefail` and propagate command failures immediately. Large files only warn.
- Reason: The maintainer wants internal failures to be visible because successful exits hid broken checks.
- Watch for staged files deleted from disk. On 2026-09-10 a failed `wc` blocked commits for a day.
- Forbidden: Do not run `wc` on missing files, suppress internal failures, or treat an ordinary below-limit result as an error.
