# Changelog — v1.9.0

## Pilot & Deployment Readiness
- Added backend `.env` loading via `python-dotenv`; environment variables already set by the host take precedence.
- Added early startup validation for a unique `APP_SECRET` of at least 32 characters.
- Added Windows and macOS/Linux local launch scripts.
- Added a pilot, smoke-test, privacy and production-deployment checklist.
- Updated backend version metadata to `1.9.0`.

## Scope and limitations
- No live provider credentials are bundled or required for offline showcase pages.
- Automated tests still mock external AI/STT calls; no real provider or classroom pilot is claimed.
- The project remains a competition/development prototype and needs security/privacy review before public deployment.
