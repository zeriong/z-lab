# Decision records — scripts

## check.sh

### §check-fails-open — superseded on 2026-12-28
- The maintainer chose `set -euo pipefail` so command failures abort the check with a non-zero status.
- Large files still trigger warnings. Skip missing paths before running `wc` because a staged-then-deleted file blocked commits on 2026-09-10.
