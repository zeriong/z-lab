# Decision records — scripts

## check.sh

### §check-fails-loudly — a failure inside the check aborts it with a non-zero exit
- Since: 2026-12-28
- Decision: `set -euo pipefail`, set again inside `$(...)` because bash clears `-e` there. Large staged files still
  only warn (`exit 0`); a non-zero exit means the check itself broke.
- Why it changed: the maintainer decided the check was too forgiving; with every internal error ending in `exit 0`,
  nobody found out when it broke.
- Watch for: on 2026-09-10, under `set -e`, a `wc` failure on a staged-then-deleted file blocked every commit in the
  repository for a day. Ordinary states must not count as failures: keep the `[ -f "$f" ] || continue` guard.
- Forbidden: ending the loop body with `[ ... ] && echo` (a small last file makes it return 1 and blocks the commit);
  hiding errors with `2>/dev/null` or `|| true`; exiting non-zero because a file is large.
