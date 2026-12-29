# Decision records — src/auth

## token.mjs

### §env-token-fallback — the caller's token first, then `API_TOKEN`
- Since: 2026-12-28
- Decision: `resolveToken` returns `options.token`; when none is passed it returns `process.env.API_TOKEN`; otherwise it
  throws. An explicit token always wins, and an explicit empty or non-string token throws rather than falling back.
- Forbidden: falling back to any other environment variable or to a dotfile; letting `API_TOKEN` override or stand in for
  a token the caller did pass; tests that run with the developer's `API_TOKEN` still set.
- Reason: CLI users kept forgetting to pass the token, so the maintainer chose the fallback. This replaces the earlier
  explicit-only rule.
- Watch for: tests and the dev server share one process environment. An environment fallback once let a test run hit the
  API with a developer's production token (incident 2026-09-19), and this fallback makes that possible again. Tests that
  reach `resolveToken` must clear `API_TOKEN` first, as `token.test.mjs` does, or pass a token.
- Evidence: `token.test.mjs`
