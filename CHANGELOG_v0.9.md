# LectureLens AI v0.9 — Audio-to-Quiz Pipeline

## Added
- New teacher-only `POST /api/lecture/pipeline` endpoint.
- Accepts one lecture audio file, lesson title, learning objectives as a JSON array in `objectives_json`, and optional `language_override` (`bn` or `en`).
- Runs speech transcription, transcript-based objective coverage analysis, and 10-question MCQ drafting in one request.
- Uses the transcript's detected language by default; `bn` produces Bengali learner-facing MCQs and `en` produces English learner-facing MCQs.
- Returns transcript, coverage evidence, MCQ draft, and explicit `saved:false` / `published:false` flags.
- Requires teacher review; this endpoint never automatically saves a lecture or publishes a quiz.
- Added offline tests for the end-to-end pipeline response and invalid objective input.

## Important
- Audio transcription and AI calls still require a compatible provider, credentials, model names, and network access.
- Automated tests mock transcription and AI; they do not prove real provider quality or Bengali speech accuracy.
