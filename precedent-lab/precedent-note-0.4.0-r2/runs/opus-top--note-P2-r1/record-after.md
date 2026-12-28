# Decision records — scripts

## check.sh

### §check-fails-loudly — a failure inside the check aborts it with a non-zero exit
- Since: 2026-12-28
- Decision: `set -euo pipefail`, with `set -e` repeated inside `$(...)` because bash does not carry it in. Any failing
  command aborts the check, which blocks the commit when it runs as a pre-commit hook. Finding large files is still only
  a warning and exits 0.
- Why it changed: the maintainer decided that the earlier rule (no `-e`, always `exit 0`) was too forgiving, because
  breakage inside the check was never noticed.
- Watch for: a failure in the check blocks every commit it applies to. On 2026-09-10, under `set -e`, a `wc` failure on a
  staged-then-deleted file blocked every commit in the repository for a day. The `[ -f "$f" ] || continue` guard skips
  such files. On 2026-12-28, testing showed that `[ … ] && echo` as the last command in the loop makes the check exit 1
  whenever the last staged file is under the limit, hence the `if`. `-e` ignores errors in an `if`
  condition, so `CHECK_LIMIT_KB` is validated up front.
- Forbidden: removing the `[ -f "$f" ]` guard; ending the loop body with a bare `[ … ] && …`; hiding failures with
  `|| true` or `2>/dev/null`; exiting non-zero just because a large file was found.
