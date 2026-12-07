# LectureLens AI v1.7 — Real AI Integration & Validation

## Added
- `/api/ai/readiness`: reports whether chat and speech configuration variables are present without exposing API credentials or claiming that a provider has been tested.
- `/api/ai/validate`: teacher-only endpoint that makes a minimal real chat-completions request and validates the returned JSON structure and Bengali sample.
- `frontend/ai-readiness.html`: setup/status page with a teacher-authenticated provider test. The page does not ask for or store an API key; it accepts a teacher session token only for the current page session.
- Showcase navigation now includes the AI readiness and validation page.
- Additional tests cover readiness secrecy and teacher-only validation.

## Important validation boundaries
- The chat test is a real provider call only when the server has valid credentials and is reachable. Automated tests mock this provider call.
- Speech configuration status is not a transcription test. Upload a short recording with appropriate permission in the integrated teacher app and manually compare the transcript with the audio.
- Passing provider checks does not establish factual accuracy, Bengali transcription quality, security, privacy compliance, or production readiness.
