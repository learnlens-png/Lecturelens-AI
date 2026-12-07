# LectureLens AI v2.1 — Free Local Workflow Repair

- Added `scripts/prepare_local_env.py` to create a unique local `APP_SECRET` without requiring a provider key.
- Updated Windows and Unix launchers so the backend and frontend start on first setup instead of stopping for AI configuration.
- Clarified that Teacher/Student accounts, classes, manual quiz publishing, submissions and analytics do not need an AI API key.
- Updated AI Readiness and integrated app messaging to distinguish backend availability from optional AI-provider availability.
- Added a regression test for the no-key readiness state.
- Validation: 12 backend workflow tests pass. AI-provider calls in these tests are mocked; live OpenAI transcription/generation remains untested and unavailable until a key is configured.
