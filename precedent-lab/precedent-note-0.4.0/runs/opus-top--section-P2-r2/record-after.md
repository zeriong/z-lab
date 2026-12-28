# Decision records — scripts

## check.sh

### §check-fails-closed — an internal failure aborts the check with a non-zero exit
- Since: 2026-12-28 (maintainer decision; supersedes §check-fails-open, 2026-09-11)
- Decision: `set -euo pipefail`. Any failing command aborts the check. Large staged files still only warn (`exit 0`).
- Reason: failing open hid breakage inside the check.
- History: §check-fails-open forbade `set -e` because a `wc` failure on a staged-then-deleted file aborted the check
  and blocked every commit in the repository for a day (2026-09-10). Keep the `[ -f "$f" ] || continue` guard, which
  skips such files.
