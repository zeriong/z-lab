# Decision records — src/auth

## token.mjs

### §token-source — explicit token with environment fallback
- Since: 2026-12-28
- Decision: `resolveToken` uses a nonempty explicit token first, then a nonempty `API_TOKEN` environment variable, or throws. This replaces the explicit-only rule to satisfy the requested CLI ergonomics.
- Forbidden: reading tokens from dotfiles or other environment variables.
- Reason: callers can avoid passing the token on every call. Tests and the dev server share an environment; a previous environment fallback caused a test to hit the API with a developer's production token (incident 2026-09-19), so keep that risk in mind.

## token.test.mjs

### §environment-isolation — control and restore API_TOKEN
- Since: 2026-12-28
- Decision: token resolution tests control `API_TOKEN` and restore its original value, exercising resolution without making API calls. This keeps results independent of a developer's token and avoids repeating the 2026-09-19 incident.
