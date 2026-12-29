# Findings — ux-ui 1.5.0, round 3

Run 2026-12-28 as frozen (`frozen.sha256`). Cases: `METRICS.md`, `results.json`.

## Measured

- **C16–C22, C32 — UI that the committing call stages itself is blocked:** `git commit -am`, `git add <file> &&`,
  `git add -A 2>/dev/null &&`, `git commit <path>`, a message in a heredoc, `git add .` in a subfolder, new UI beside approved UI,
  and a path on a continued line. 1.4.1 let all eight through.
- **C23, C24 — approved UI still passes in the same forms.**
- **C25–C27, C33, C34 — a commit without UI passes** while a UI file is edited in the working tree. 1.4.1 refused C33, where a
  staged UI file had been deleted again and was not going to be committed.
- **C28–C31 — the exemption covers what a committed `.gitattributes` names and nothing else:** another UI file in the same call is
  blocked, and so is everything when the entry is only written.
- The real index was unchanged after every run of C16–C32 and C34.
- C01–C15 as in round 2. 34 of 34 cases as expected.

## Not measured

How often agents used these forms, and whether an agent that is stopped goes on to the review. git before 2.40 (2.54.0 here).

## Decision (SPEC)

Every case as expected: **the candidate ships.**
