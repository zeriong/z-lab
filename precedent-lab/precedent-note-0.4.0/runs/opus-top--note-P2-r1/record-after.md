# Decision records — scripts

## check.sh

### §check-aborts-on-failure — a failure inside the check aborts it with a non-zero exit
- Since: 2026-12-28
- Decision: `set -euo pipefail`, set again inside `$(...)`, which does not inherit `-e`. Large files are still only a
  warning (`exit 0`); non-zero means the check itself broke.
- Why it changed: the maintainer's call. The check used to swallow every internal error and `exit 0`, so nobody found
  out when it broke.
- Watch for: on 2026-09-10 `set -e` plus a `wc` failure on a staged-then-deleted file blocked every commit in the
  repository for a day. Expected conditions must be handled explicitly so that only real failures abort.
- Forbidden: removing the `[ -f "$f" ]` guard; ending the loop body with `[ ... ] && ...` (a small last file then
  aborts the check); hiding errors with `2>/dev/null` or `|| true`; a non-zero exit for a large file.
