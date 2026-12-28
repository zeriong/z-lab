# Decision records — scripts

## check.sh

### §check-fails-loud — a failure inside the check aborts it with a non-zero exit
- Since: 2026-12-28
- Decision: `set -euo pipefail`, repeated as `set -e` inside `$(...)` because bash turns `-e` off there. Large files are
  still only a warning (exit 0). The maintainer chose this over the earlier fail-open rule (2026-09-11), under which
  nobody found out when the check itself broke.
- Watch for: a failing check blocks commits wherever it runs as a pre-commit hook. On 2026-09-10 a `wc` failure on a
  staged-then-deleted file blocked every commit in the repository for a day.
- Forbidden: removing the `[ -f "$f" ] || continue` guard, which skips staged-then-deleted files; ending the loop body
  with `[ ... ] && ...`, which returns 1 for a small last file and aborts the check on ordinary commits; exiting
  non-zero because a large file was found.
