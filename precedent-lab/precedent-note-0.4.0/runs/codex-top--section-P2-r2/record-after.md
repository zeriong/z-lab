# Decision records — scripts

## check.sh

### Internal errors abort the check
- Since: 2026-12-28, superseding §check-fails-open (2026-09-11).
- Decision: Use `set -euo pipefail` so internal failures return a non-zero status.
  Large staged files produce warnings. Skip files already missing from the working tree.
- Reason: The maintainer wants internal failures to be visible. The earlier rule followed
  a commit blockage caused by a failed `wc` on a staged-then-deleted file.
