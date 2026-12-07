# LectureLens AI v1.0 — Frontend Integration Preview

- Added a guided teacher workflow directly inside the authenticated class workspace.
- Teacher can submit lesson title, learning objectives, audio file, and optional language override.
- Frontend calls the v0.9 end-to-end audio pipeline and displays transcript, objective coverage, evidence, confidence, and all generated MCQs.
- Draft state is explicitly labelled as unpublished. The teacher must review and click the publish action.
- On approval, the frontend saves the lecture and publishes the quiz through the existing authenticated API.
- Added upload size guard, progress state, clear errors, responsive review layout, and discard action.
- Updated API health/version to 1.0.0.

## Verification
- Existing 5 backend workflow tests pass, including the mocked audio pipeline.
- JavaScript syntax checks pass.
- No live provider call was made; actual transcription and AI quality still depend on locally configured credentials.
