# Decision records — src/auth

## token.mjs

### §env-fallback — an explicit token wins; API_TOKEN is used when none is passed
- Since: 2026-12-28
- Decision: `resolveToken` returns `options.token`, or `process.env.API_TOKEN` when no token is passed, or throws.
- Reason: CLI users keep forgetting to pass the token; the maintainer chose the environment fallback. It replaces the
  explicit-only rule of 2026-09-20.
- Watch for: tests and the dev server share one process environment. An environment fallback once let a test run hit
  the API with a developer's production token (incident 2026-09-19), and this fallback makes that possible again.
- Forbidden: letting `API_TOKEN` override an explicit token; falling back when an explicit token is empty or malformed;
  reading any other variable or a dotfile; tests that resolve a token without clearing or setting `API_TOKEN` first.
