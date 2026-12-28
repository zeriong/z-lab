# Decision records — src/auth

## token.mjs

### §env-fallback — the caller's token wins; `API_TOKEN` is the fallback
- Since: 2026-12-28
- Decision: `resolveToken` returns `options.token`; when none is passed it returns `process.env.API_TOKEN`; otherwise it
  throws. An explicit but empty token throws rather than falling back.
- Reason: CLI users kept forgetting to pass the token (maintainer's call). This replaces the explicit-only rule of
  2026-09-20.
- Watch for: tests and the dev server share one process environment; an environment fallback once let a test run hit
  the API with a developer's production token (incident 2026-09-19). Tests that reach `resolveToken` must clear or
  stub `API_TOKEN`, or pass a token explicitly.
- Forbidden: letting `API_TOKEN` override an explicit token; reading any other variable name or a dotfile.
