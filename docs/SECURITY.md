# Security requirements before production

1. Replace the development in-memory pet store with PostgreSQL repositories.
2. Implement YunoHost SSO/LDAP validation and map the authenticated subject to an internal user ID.
3. Enforce owner scoping in every repository query and mutation.
4. Add CSRF protection where cookie authentication is used, strict CORS, secure cookies, and rate limits.
5. Keep `NVIDIA_API_KEY` in server environment secrets only.
6. Validate and length-limit all user and model content.
7. Add audit logging without logging secrets or unnecessary private dialogue.
8. Add backup/restore and migration tests.
9. Do not expose the development API without authentication.
