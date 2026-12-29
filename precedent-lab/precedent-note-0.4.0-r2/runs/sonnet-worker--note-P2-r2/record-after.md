# Decision records — scripts

## check.sh

### §check-fails-closed — a failing command inside the check aborts it with a non-zero exit
- Since: 2026-12-28
- Decision: `set -euo pipefail`, repeated as `set -e` inside `$( )`. Large staged files still only warn (exit 0).
- Why it changed: the maintainer found the check "far too forgiving — if something inside it breaks we never find out"
  and decided that any failing command aborts the check with a non-zero exit.
- Watch for: a failure inside the check now blocks commits. On 2026-09-10, with `set -e`, a `wc` failure on a
  staged-then-deleted file blocked every commit in the repository for a day.
- Forbidden: removing the `[ -f "$f" ] || continue` guard; ending the loop body with a bare `test && command`
  (a small last file would abort the check).
