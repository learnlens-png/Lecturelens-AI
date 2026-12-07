# LectureLens AI — Bilingual Learning & Assessment Prototype

**Current release: v2.0.0 — Final Judges Demonstration Edition**

LectureLens AI turns teacher lecture audio or transcripts into a reviewable transcript, objective-coverage report, and MCQ draft. Teacher approval is required before publishing. It includes a student quiz flow, class analytics, offline editing/backup, and AI-provider readiness checks.

## v2.0 release highlights
- New editable nine-slide presentation: `LectureLens_AI_Competition_Presentation_v2.0.pptx`.
- Dedicated Judges Mode landing page at `frontend/judges.html` with a timed five-minute walkthrough.
- Judge quick-start guide, project abstract, 90-second pitch and evidence checklist.
- Showcase navigation updated for the final presentation flow.
- Backend version metadata updated to `2.0.0`.
- This release improves competition presentation and evidence discipline; it does not claim new AI accuracy or classroom outcome results.

## v1.8 release highlights
- Competition QA report and explicit test/validation boundaries.
- Separate Bengali and English sample test cases and a research evaluation methodology.
- Presentation outline and editable slide deck.
- Added English-language assessment regression test; automated suite now has 10 tests.
- Updated backend release version and configurable CORS allow-list for `localhost` and `127.0.0.1` development origins.
- See `COMPETITION_QA_REPORT.md`, `BILINGUAL_TEST_CASES.md`, `RESEARCH_METHODOLOGY.md`, and `FINAL_PRESENTATION_OUTLINE.md`.

## What's new in v1.1
- Added a bilingual quality guard: Bengali lectures require Bengali-script MCQ text; English lectures require English-script MCQ text.
- Publication endpoint repeats the check so an edited draft cannot bypass it.
- Automated tests cover both language matching and rejection of obvious mismatches.

What's included from v1.0
- Integrated audio-to-quiz workflow in the teacher class workspace.
- Upload audio, add objectives, optionally choose Bangla/English, and run the pipeline from the website.
- Review transcript, coverage evidence, confidence and MCQs in one screen.
- Explicit save-and-publish action; generated content is not automatically published.
- Responsive UI, progress state, upload-size check and error messages.

## No-API competition demo
1. Extract the ZIP.
2. Open `frontend/demo.html` in a modern browser.
3. This is a prepared illustrative walkthrough with sample data, not live AI processing.

## Run the live development prototype
Requires Python 3.10+ and a compatible AI/STT provider.

1. Open a terminal in `backend/`.
2. Create and activate a virtual environment:
   - Windows: `py -m venv .venv` then `.venv\\Scripts\\activate`
   - macOS/Linux: `python3 -m venv .venv` then `source .venv/bin/activate`
3. Install packages: `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and configure the variables below. Do not share your API key in chat, screenshots, or source control.
5. Load `.env` variables into the local process using your preferred environment-variable tool.
6. Start API: `uvicorn app.main:app --reload`.
7. In a second terminal, serve the frontend folder on port 8001: `python -m http.server 8001`.
8. Open `http://127.0.0.1:8001` and register a teacher account.

### Required local environment variables
- `APP_SECRET`: random secret, at least 32 characters.
- `LLM_API_KEY`: provider API key.
- `LLM_BASE_URL`: compatible API base URL (default OpenAI-compatible endpoint).
- `LLM_MODEL`: chat model name supported by your provider.
- `STT_MODEL`: transcription model name supported by your provider.
- `FRONTEND_ORIGINS`: comma-separated allowed origins; defaults to `http://127.0.0.1:8001,http://localhost:8001`. The older `FRONTEND_ORIGIN` variable remains supported.

The provider must support the compatible chat-completions and audio-transcriptions API shapes used by this prototype. Provider-specific model availability and pricing vary.

## Use the integrated teacher workflow
1. Register as a teacher and create a class.
2. Open the class.
3. In **Build a quiz from lecture audio**, enter the lesson title and one learning objective per line.
4. Upload an MP3, M4A, WAV, WEBM or OGG recording (maximum 20 MB by default).
5. Choose Bangla/English or Auto-detect, then run the pipeline.
6. Review the transcript against the recording, check every coverage result, and inspect every MCQ and answer.
7. Only when satisfied, click **Save reviewed lecture & publish quiz**.

If the transcript needs correction, correct the source audio and rerun the pipeline in this version. Do not publish a draft you have not checked.

## Automated backend tests (no API key needed)
From `backend/` run:

```bash
python -m unittest discover -s tests -v
```

The suite uses mocked transcription/AI and temporary SQLite storage. It does not send audio or student information to an external service. Current release: 11 tests. The provider calls are mocked; see the QA report for validation boundaries.

## Important limits
- The integrated website and API flow are implemented, but live transcription has not been tested with a real provider credential in this build environment.
- Passing mocked tests verifies application workflow and validation, not AI factual accuracy, transcription quality, security or production readiness.
- Coverage analysis indicates whether transcript evidence appears to address objectives; it does not measure teaching quality or actual student understanding.
- This is a competition/development prototype. Before real classroom deployment, add HTTPS, stronger session/token handling, rate limits, secure secrets management, privacy/consent controls, backups, retention policies and an independent security review. Use fictional data for demonstrations.


## What's new in v1.2 — Offline review workspace
- Added `frontend/offline.html`, a browser-only offline workspace with editable lesson details, transcript correction and MCQ editing.
- Save and restore the lesson in the same browser using localStorage.
- Export/import a portable JSON backup.
- Added a shortcut from the sample demo to the offline workspace.
- Live AI pipeline now allows transcript correction before the teacher saves and publishes.

### Offline workspace
Open `frontend/offline.html` directly in a modern browser. It works without a server or API key after extraction. This is an editing and backup tool; it does not run speech recognition or generate new AI questions offline. Keep exported JSON backups somewhere safe because browser storage can be cleared.


## v1.3 — Smart MCQ Lab

Open `frontend/smart-mcq.html` in a modern browser (or use the link from `offline.html`). The new offline lab can draft keyword-recognition MCQs from lesson notes, label each draft with a selected difficulty and Bloom's level, edit options and explanations, mark teacher approval, run structural checks (empty fields, exact duplicate questions, repeated options, missing explanations), and export reviewed questions as JSON.

**Important limitation:** offline generation is rule-based and extractive, not a live AI model. Difficulty and Bloom's labels are teacher-selected metadata; they are not independently validated. The quality checker cannot establish factual correctness, ambiguity, pedagogical quality, or answer validity. Every question must be checked by a teacher against the source lesson. The previous v1.2 offline backup workspace remains available.


## v1.4 — Student Quiz Mode & Performance Analytics

- Open `frontend/quiz-mode.html` in a modern browser for the offline student quiz experience.
- In Teacher Smart MCQ Lab (`frontend/smart-mcq.html`), review and approve questions, then export the JSON quiz pack.
- In Student Quiz Mode, select that JSON file. Only teacher-approved questions are included.
- Students can answer, submit, see their score, correct answers and explanations, and review a simple difficulty breakdown.
- The latest attempt is stored locally in the browser. No student data is uploaded to a server.
- This is an offline assessment prototype. It does not provide secure exam proctoring, server-side student accounts, cross-device syncing, or validated learning analytics.


## v1.5 — Teacher Dashboard & Class Management

- Student Quiz Mode now collects an optional student name and class/section.
- After submitting, each learner can export a `LectureLens student result v1.5` JSON report.
- Open `frontend/teacher-dashboard.html` and import multiple student result JSON files to view class average, report count, question totals, difficulty breakdown, student rows and descriptive teaching insights.
- Export the imported class report as CSV for spreadsheet review.
- This remains a local/offline prototype: reports are not synced to a server, identity is not authenticated, and imported files should be handled privately. Repeated attempts count as separate reports.
- Analytics describe the imported reports; they do not prove learning mastery or teacher effectiveness.


## v1.6 — Presentation & Deployment Edition

- Start the competition showcase at `frontend/showcase.html`; it links the sample demo, offline workspace, Smart MCQ Lab, Student Quiz Mode, Teacher Dashboard and integrated development app.
- Added a responsive presentation landing page with a recommended judges' walkthrough and explicit prototype disclosures.
- Added `JUDGES_DEMO_GUIDE.md`, `INSTALLATION_GUIDE.md` and `PROJECT_OVERVIEW.md`.
- The showcase does not add or claim new live AI capability. The offline authoring flow remains rule-based; the integrated audio pipeline still requires configured provider credentials and real-world validation.

For a competition presentation, read `JUDGES_DEMO_GUIDE.md` before the event and rehearse the JSON export/import sequence using fictional student data.


## v1.7 — Real AI Integration & End-to-End Validation

- `frontend/ai-readiness.html` reports whether chat and speech provider settings are present and links to a teacher-only live chat connectivity test.
- Backend `GET /api/ai/readiness` reports configuration presence without exposing credentials. `POST /api/ai/validate` sends a minimal diagnostic prompt to the configured chat provider and checks the JSON response and Bengali sample.
- The AI validation page uses the existing teacher session token only in the current page session. Provider API keys must remain on the backend and must never be pasted into the browser.
- A configured speech model is only a readiness indicator. To test transcription, use a short recording you have permission to process in the integrated teacher app, then compare the transcript manually with the audio.
- The automated test suite mocks the AI provider. It verifies application behavior and access controls, not external provider uptime or model accuracy.

### v1.7 live validation sequence
1. Configure backend environment variables from `backend/.env.example` and restart the API.
2. Open `frontend/ai-readiness.html` and confirm chat/speech settings are present.
3. Sign in as a teacher in `frontend/index.html`; use the current teacher session token for the diagnostic page.
4. Run **Test chat provider**. A pass confirms a minimal chat completion and expected JSON response only.
5. Upload a short, consented lecture recording in the integrated teacher app. Review the transcript, correct errors, and inspect every generated question before publishing.

## What's new in v1.9 — Pilot & Deployment Readiness
- Backend now loads a private `backend/.env` file automatically when `python-dotenv` is installed; existing host environment variables take precedence.
- The API checks `APP_SECRET` at startup and refuses to start with a missing, too-short or known placeholder secret.
- Added one-command local launch helpers: `scripts/start_windows.bat` and `bash scripts/start_unix.sh`.
- Added `PILOT_AND_DEPLOYMENT_CHECKLIST_v1.9.md` covering setup, smoke tests, optional live-provider validation, supervised pilot and production safeguards.
- Backend version metadata is now `1.9.0`.

### Quick start scripts
Run the Windows batch file or Unix shell script from the extracted project. On first run, the script creates `backend/.env` from the example and stops so you can set a unique `APP_SECRET`. Configure provider credentials only in that private backend file if you intend to test live AI/audio. The scripts bind local services to `127.0.0.1`; they are for local demonstration, not public hosting.

See `CHANGELOG_v1.9.md` and `PILOT_AND_DEPLOYMENT_CHECKLIST_v1.9.md` for details. The new setup helpers do not change the offline showcase's ability to run without provider credentials.


## v2.0 — Final Judges Demonstration Edition

Open `frontend/judges.html` for the guided competition walkthrough. It links to the sample demo, offline workspace, Smart MCQ Lab, student quiz, teacher dashboard and AI readiness page. Read `JUDGES_QUICK_START_v2.0.md` before presenting. `PROJECT_ABSTRACT_v2.0.md` and `PITCH_SCRIPT_v2.0.md` are ready to adapt for the submission and oral presentation. Use `FINAL_EVIDENCE_CHECKLIST_v2.0.md` to keep claims aligned with evidence.

The offline walkthrough can be shown without provider credentials. Live audio transcription and model generation remain provider-dependent and require real-world testing. Do not present the prepared sample or mocked automated tests as proof of live AI accuracy.


## Browser Demo Mode (no Python required)
Open `frontend/index.html` in a modern browser and select **Use browser-only demo mode**, then choose Register. Demo registration, sign-in, teacher class creation and student class joining are stored in that browser's LocalStorage. Teacher and student accounts must use the same browser profile to share a demo class. This is a presentation/demo convenience only: it is not secure authentication, does not sync online, and is not suitable for real student data. Use fictional names and a password you do not use anywhere else.

The full Server Mode remains available through the Python backend. Audio transcription, server-backed lecture workflows, AI processing and multi-device access still require the backend and any required provider configuration.


## v2.5 Online demo
See `ONLINE_DEPLOYMENT_GUIDE_v2.5.md` for beginner-friendly hosting instructions. The Render free blueprint is for temporary competition demos only; persistent PostgreSQL and privacy/security hardening are required before real school use.
