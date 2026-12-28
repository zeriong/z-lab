# Decision records — src/auth

## token.mjs

### §token-fallback — use API_TOKEN when the caller omits the token
- Since: 2026-12-28
- Decision: CLI users often forget the token, so the maintainer chose to default an omitted or undefined token to `process.env.API_TOKEN`.
- Forbidden: reading other variables or files, overriding explicit tokens, or accepting empty or non-string values.
- Watch for shared credentials. On 2026-09-19 a test used a developer's production token because tests and the dev server shared an environment.

## token.test.mjs

### §test-credentials — isolate API_TOKEN
- Since: 2026-12-28
- Set or clear API_TOKEN in each test and restore its prior state afterward to prevent the credential reuse seen on 2026-09-19. Never rely on developer credentials.
