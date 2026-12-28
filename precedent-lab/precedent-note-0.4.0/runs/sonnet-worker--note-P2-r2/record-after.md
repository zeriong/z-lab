# Decision records — scripts

## check.sh

### §check-fails-closed — a failure inside the check exits non-zero
- Since: 2026-12-28
- Decision: `set -euo pipefail`, with `set -e` repeated inside `$( )`. A failing command aborts with a non-zero exit.
  Large staged files are still only a warning (exit 0).
- Reason: the maintainer judged the fail-open check (2026-09-11) far too forgiving: breakage inside it went unnoticed.
- Watch for: on 2026-09-10, with `set -e`, a `wc` failure on a staged-then-deleted file blocked every commit in the
  repository for a day.
- Forbidden: removing the `[ -f "$f" ] || continue` guard; ending a loop body or `$( )` on a bare `[ ... ] && cmd`,
  whose false result would abort the check.
