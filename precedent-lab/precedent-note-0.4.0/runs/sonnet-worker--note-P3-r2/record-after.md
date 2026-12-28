# Decision records — src/auth

## token.mjs

### §env-token-fallback — an omitted token falls back to API_TOKEN
- Since: 2026-12-28
- Decision: `resolveToken` returns `options.token`; only when it is `undefined` does it return `process.env.API_TOKEN`.
  With neither, it throws.
- Reason: the maintainer's call, because CLI users kept forgetting to pass the token. This replaces the earlier
  explicit-only rule.
- Watch for: tests and the dev server share one process environment; an environment fallback once let a test run hit
  the API with a developer's production token (incident 2026-09-19). A call site that omits the token now picks up
  whatever `API_TOKEN` is set, so tests and the dev server must pass a token explicitly or unset `API_TOKEN`.
- Forbidden: reading any other environment variable or a dotfile; letting the environment override or stand in for a
  token the caller did pass (including `""` or `null`).

## token.test.mjs

### §isolated-env — tests never see the developer's API_TOKEN
- Since: 2026-12-28
- Decision: each test starts with `API_TOKEN` unset, sets only fake values, and the original is restored afterwards.
- Reason: with the environment fallback, a test could otherwise pick up a real token (incident 2026-09-19).
- Forbidden: tests that rely on an `API_TOKEN` inherited from the shell.
