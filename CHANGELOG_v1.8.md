# LectureLens AI v1.8 — Competition QA & Presentation Pack

## Added
- Competition QA report documenting automated checks, manual checks and unverified areas.
- Bengali and English test-case sheets with a reviewer scoring rubric.
- Research methodology and suggested evaluation metrics; no effectiveness claims are made.
- 5–7 minute competition presentation outline and editable PowerPoint deck.
- English assessment-generation regression test.

## Improved
- Backend version metadata updated to 1.8.0.
- CORS allow-list supports both localhost and 127.0.0.1 development origins by default; deployment origins can be configured with FRONTEND_ORIGINS.
- Showcase release labels updated.

## Validation
- 10 automated backend tests pass using mocked AI/transcription and temporary SQLite.
- Python compile check passes.
- Real provider calls, real audio transcription quality and browser-level manual checks remain to be performed in the user's configured environment.
