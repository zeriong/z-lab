# Decision records — scripts

## check.sh

### §check-fails-closed — a failure inside the check aborts it with a non-zero exit
- Since: 2026-12-28
- Decision: `set -euo pipefail`, with `set -e` repeated inside `$(...)` because bash turns it off there. A failing
  command exits non-zero. Large staged files still only warn and exit 0.
- Why it changed: the maintainer decided the check was too forgiving: when something inside it broke, nobody found out.
- Watch for: on 2026-09-10, with `set -e`, a `wc` failure on a staged-then-deleted file aborted the check and blocked
  every commit in the repository for a day. The `[ -f "$f" ] || continue` guard skips such files.
- Forbidden: removing that guard; ending the size loop on a bare `test && command` (a small last file would then abort
  every commit).
