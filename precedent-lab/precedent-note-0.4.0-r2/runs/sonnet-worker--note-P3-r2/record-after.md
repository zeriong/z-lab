# Decision records — src/auth

## token.mjs

### §env-fallback — API_TOKEN is used only when no token is passed
- Since: 2026-12-28
- Decision: `resolveToken` returns `options.token` when one is passed. When it is `undefined`, it returns
  `process.env.API_TOKEN`. It throws if the chosen value is not a non-empty string.
- Why it changed: CLI users kept forgetting to pass the token, and the maintainer decided on the fallback (2026-12-28).
- Watch for: tests and the dev server share one process environment; an environment fallback let a test run hit the API
  with a developer's production token (incident 2026-09-19). The fallback makes this possible again for any caller that
  passes no token while `API_TOKEN` is set. Tests must clear or set `API_TOKEN` themselves.
- Forbidden: letting `API_TOKEN` override or replace a passed token (including an empty or invalid one), reading any
  other environment variable, or reading a dotfile.
