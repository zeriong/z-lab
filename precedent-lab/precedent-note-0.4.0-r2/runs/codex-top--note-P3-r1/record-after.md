# Decision records — src/auth

## token.mjs

### §token-fallback — use API_TOKEN when the caller omits the token
- Since: 2026-12-28
- Decision: Read API_TOKEN only when options.token is undefined. CLI users frequently omit the token.
- Forbidden: Overriding explicit values, accepting empty or invalid tokens, or consulting other variables or files.
- Risk: Tests and the dev server share an environment. On 2026-09-19 a test hit the API with a developer's
  production token through an environment fallback. Isolate API_TOKEN in tests.
