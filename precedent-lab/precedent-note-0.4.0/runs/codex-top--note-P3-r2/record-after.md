# Decision records — src/auth

## token.mjs

### §token-fallback — CLI users can supply API_TOKEN
- Since: 2026-12-28
- Decision: When options.token is undefined, resolveToken reads process.env.API_TOKEN.
  The selected value must be a nonempty string.
- Reason: CLI users frequently omit the token, so the maintainer chose API_TOKEN as a default.
- Risk: On 2026-09-19 a test used a developer's production token from the shared dev server
  environment. Tests exercising the fallback must control and restore API_TOKEN.
- Forbidden: Reading other environment variables or dotfiles for credentials, or silently
  replacing an invalid explicit token.
