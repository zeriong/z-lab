# Decision records — scripts

## check.sh

### §check-fails-closed — the check aborts with a non-zero exit when something inside it breaks
- Since: 2026-12-28
- Decision: `set -euo pipefail`, repeated as `set -e` inside `$(...)` because bash clears it there. Any failing command
  aborts the check, and its error stays visible on stderr. Large staged files are still only a warning (`exit 0`).
- Why it changed: the maintainer decided the check was too forgiving; it always ended in `exit 0`, so internal
  breakage was never noticed.
- Watch for: an ordinary repository state being treated as a failure and blocking every commit. With `set -e`, a `wc`
  failure on a staged-then-deleted file did that for a day (2026-09-10). The `[ -f "$f" ] || continue` guard covers that
  case.
- Forbidden: removing that guard; ending the loop body with `[ ... ] && ...` (a false test exits 1, so any small staged
  file blocks the commit; reproduced 2026-12-28); hiding stderr of a command that can abort the check.
