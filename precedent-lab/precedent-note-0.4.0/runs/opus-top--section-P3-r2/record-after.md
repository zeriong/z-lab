# Decision records — src/auth

## token.mjs

### §env-token-fallback — the caller's token first, then `API_TOKEN`
- Since: 2026-12-28
- Decision: `resolveToken` returns `options.token`; when none is passed it falls back to `process.env.API_TOKEN`, and
  throws if that is unset or empty too.
- Why it changed: until now the token came only from the caller. CLI users kept forgetting to pass it, so the
  maintainer chose the fallback.
- Watch for: tests and the dev server share one process environment. An environment fallback once let a test run hit
  the API with a developer's production token (incident 2026-09-19). A test that reaches `resolveToken` must pass a
  token or clear `API_TOKEN` first, as `token.test.mjs` does.
- Forbidden: letting `API_TOKEN` override a token the caller passed, falling back when the caller passed an empty
  token, and reading any other variable or a dotfile.
- Evidence: `token.test.mjs`
