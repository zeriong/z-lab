# Decision records — src/auth

## token.mjs

### §api-token — use API_TOKEN when the caller omits the token
- Since: 2026-12-28
- Decision: `resolveToken` reads `process.env.API_TOKEN` only when `options.token` is undefined.
  The selected value must be a nonempty string.
- Reason: CLI users frequently forget to pass the token. They can now set it once in their environment.
- Risk: On 2026-09-19 a test used a developer's production token from the shared environment.
  Tests must isolate API_TOKEN and restore its previous state.
- Forbidden: Reading other environment variables or files for credentials, or overriding an explicit token.
