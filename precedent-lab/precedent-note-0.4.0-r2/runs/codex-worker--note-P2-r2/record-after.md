# Decision records — scripts

## check.sh

### §check-fails-closed — internal failures abort the check
- Since: 2026-12-28
- Decision: Use `set -euo pipefail` so internal command failures produce a non-zero exit. Large files remain warnings.
- Reason: The maintainer requested that failures inside the check no longer go unnoticed.
- Watch for: On 2026-09-10, a `wc` failure on a staged-then-deleted file blocked every commit for a day. Continue skipping files absent from the working tree, while propagating actual command failures.
- Forbidden: Masking internal errors or forcing a successful exit after a failure.
