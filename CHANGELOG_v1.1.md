# LectureLens AI v1.1 — Bilingual MCQ Quality Guard

## Added
- Language-script validation for learner-facing MCQ questions, all four options, and explanations.
- The same validation runs when a teacher publishes a quiz, protecting against edited or tampered drafts.
- Bengali lecture MCQs must contain Bengali script; English lecture MCQs must contain Latin-script text and no Bengali script.
- Added automated tests for language matching and publication rejection on obvious language mismatch.
- API health endpoint now reports version 1.1.0.

## Important limitation
This is a lightweight script-mismatch check, not a translation-quality detector. It cannot prove that a question is grammatically correct, faithful to the transcript, or pedagogically sound. Teacher review remains mandatory.
