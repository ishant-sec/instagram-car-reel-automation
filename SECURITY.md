# Security Policy

## Reporting a Vulnerability

If you discover a security vulnerability or accidentally exposed credential in this repository, please **do not** open a public issue.

Instead, contact the repository owner directly or rotate the affected credentials immediately:
- **Instagram Graph API:** Revoke and regenerate `IG_ACCESS_TOKEN` in Meta for Developers.
- **GitHub Actions:** Update or remove affected values in **Settings → Secrets and variables → Actions**.

## Best Practices

- Never commit `.env` files, `IG_ACCESS_TOKEN`, `IG_USER_ID`, or `PEXELS_API_KEY` to the repository.
- Always store sensitive credentials in **GitHub Repository Secrets**.
