# OmniFactory Workers

This directory is reserved for Cloudflare Workers that handle API routing,
provider integration, authentication, and durable task state.

Workers should:

- Validate and sanitise task inputs
- Keep API keys in Worker secrets
- Add request limits and audit records
- Return structured agent responses
- Never log API keys or unnecessary personal data
