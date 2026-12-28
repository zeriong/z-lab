# Decision records — src/auth

## token.mjs

### §token-env-fallback — the caller's token wins, then `API_TOKEN`
- Since: 2026-12-28
- Decision: `resolveToken` returns `options.token`; when none is passed it falls back to `process.env.API_TOKEN`, and
  throws if that is missing or empty too. An explicit empty token throws instead of falling back.
- Forbidden: letting `API_TOKEN` override an explicit token, reading any other variable, or reading a dotfile.
- Reason: CLI users kept forgetting to pass the token, so the maintainer replaced the earlier explicit-only rule.
- Watch for: tests and the dev server share one process environment. An environment fallback once let a test run hit the
  API with a developer's production token (incident 2026-09-19). Tests that reach `resolveToken` must clear or stub
  `API_TOKEN` or pass a token explicitly.
- Evidence: `token.test.mjs`
