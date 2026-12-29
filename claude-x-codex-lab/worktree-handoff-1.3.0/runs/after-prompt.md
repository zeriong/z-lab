# Task 1: slug helper
## Context
A small helper library needs a slug function.
## Project context
Read before starting: README.md
## Scope
Files you may change: src/slug.mjs, src/slug.test.mjs
Do not change: anything else
Leave your changes uncommitted in the working tree; the coordinator commits them.
## Requirements
1. Create src/slug.mjs exporting slug(text): lower case, runs of other characters become one `-`, no `-` at either end.
2. Create src/slug.test.mjs with node:test covering it.
## Constraints
No dependencies.
## Done when
`node --test src/` passes.
## If you are unsure
<Orca: ask the coordinator before touching anything outside Scope.
 Standalone: don't guess on scope — stay inside it and list the question under Uncertain.>
## Return format
### Changed files
### Replaced precedents (each recorded decision you overwrote, e.g. in a PRECEDENT.md: path and section, old → new,
                        what the old one had prevented, the requirement that called for it; also when the task
                        dictated it; "none" otherwise)
### Key decisions        (choices the spec didn't dictate)
### Uncertain            (assumptions, TODOs, unverified points)
### Gate result          (the done-when command and its outcome)