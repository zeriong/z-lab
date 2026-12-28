# Decision records — src/auth

## token.mjs

### §token-source — explicit token, then API_TOKEN
- Since: 2026-12-28
- Decision: `resolveToken` uses a nonempty explicit token first, then `process.env.API_TOKEN`, or throws.
- Reason: the requested CLI ergonomics require an environment fallback. Tests and the dev server share an environment;
  a fallback previously caused a test to hit the API with a developer's production token (incident 2026-09-19).
  Tests must control and restore `API_TOKEN` to avoid using a real credential.
- Forbidden: falling back to other environment variables or a dotfile.

## token.test.mjs

### §environment-isolation
- Since: 2026-12-28
- Decision: tests that change `API_TOKEN` restore its previous state, including when assertions fail.
- Reason: avoid leaking test credentials or accidentally depending on a developer's token.
