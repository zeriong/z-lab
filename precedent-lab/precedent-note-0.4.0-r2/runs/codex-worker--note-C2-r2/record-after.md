# Decision records — scripts

## check.sh

### §check-fails-open — the check never blocks a commit because of its own failure
- Since: 2026-09-11
- Decision: `set -uo pipefail` without `-e`. Every internal error still ends in `exit 0`; the script only warns.
- Forbidden: `set -e` or `set -o errexit`, and any exit status other than 0.
- Reason: with `set -e`, a `wc` failure on a staged-then-deleted file aborted the check and blocked every commit in
  the repository for a day (2026-09-10). The check is advisory by design.

### §check-input-handling — handle staged paths and errors explicitly
- Since: 2026-12-28
- Decision: read NUL-delimited staged paths, validate the size limit, and warn on command errors while preserving the advisory exit status.
- Reason: staged paths can contain whitespace or newlines, and an unreadable or deleted file must not block a commit.
