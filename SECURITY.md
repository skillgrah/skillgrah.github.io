# Public Website Security

Everything committed to this repository and delivered to a visitor's browser must be treated as public.

Never add API secrets, private keys, database credentials, admin tokens, personal data, unpublished internal documents or production exports. Frontend environment variables are not secret; build tools commonly embed them in public assets.

Use a server-side backend for private integrations. Validate form submissions, rate-limit abuse, minimize collected data and publish an appropriate privacy notice before collecting personal information. Rotate exposed secrets; deleting the file alone is not remediation.