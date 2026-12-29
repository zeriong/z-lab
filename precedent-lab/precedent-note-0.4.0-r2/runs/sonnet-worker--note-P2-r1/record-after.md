# Decision records — scripts

## check.sh

### §check-fails-closed — a failure inside the check aborts it with a non-zero exit
- Since: 2026-12-28
- Decision: `set -euo pipefail`, repeated as `set -e` inside `$(...)`, which does not inherit it. Any failing command
  exits non-zero. Large staged files alone only warn and exit 0.
- Changed because: the maintainer found the old fail-open check far too forgiving ("if something inside it breaks we
  never find out") and decided that any failing command must abort it.
- Watch for: a failure here can block commits. On 2026-09-10, under `set -e`, a `wc` failure on a staged-then-deleted
  file blocked every commit in the repository for a day. The `[ -f "$f" ] || continue` guard skips such files.
- Forbidden: removing that guard; ending the loop body in `[ ... ] && echo` (a small last file would then abort the
  check); hiding errors with `2>/dev/null` or `|| true`.
