# Decision records — src/auth

## token.mjs

### §env-token-fallback — the caller's token wins, then `API_TOKEN`
- Since: 2026-12-28
- Decision: `resolveToken` returns `options.token`; when none is passed (`undefined` or `null`) it falls back to
  `process.env.API_TOKEN`; otherwise it throws. The maintainer chose this because CLI users kept forgetting to pass
  the token. It replaces the rule that the token comes only from the caller.
- Forbidden: letting `API_TOKEN` override a passed token, using it in place of a passed empty token, or falling back
  to any other variable or to a dotfile.
- Watch for: tests and the dev server share one process environment; an earlier environment fallback let a test run
  hit the API with a developer's production token (incident 2026-09-19). Tests that reach `resolveToken` must clear
  `API_TOKEN` or pass a token.
