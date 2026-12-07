# LectureLens AI v1.9 — Pilot & Deployment Checklist

This release improves local setup and adds a disciplined pilot checklist. It does **not** certify the application as production-ready.

## 1. Before first run
- [ ] Use Python 3.10 or newer.
- [ ] Extract the complete project folder; keep `backend/`, `frontend/`, and `scripts/` together.
- [ ] Run `scripts/start_windows.bat` on Windows or `bash scripts/start_unix.sh` on macOS/Linux.
- [ ] On first run, edit `backend/.env` and replace the sample `APP_SECRET` with a unique random value of at least 32 characters.
- [ ] Keep `backend/.env` private. Never upload it to a public repository or share screenshots containing secrets.
- [ ] Configure `LLM_API_KEY`, `LLM_MODEL`, and (if testing audio) `STT_MODEL` only when you have an eligible provider account.
- [ ] Restart the backend after changing `.env`.

## 2. Local smoke test
- [ ] Open `http://127.0.0.1:8000/health`; confirm status is `ok` and version is `1.9.0`.
- [ ] Open `http://127.0.0.1:8001/showcase.html`.
- [ ] Open `demo.html`, `offline.html`, `smart-mcq.html`, `quiz-mode.html`, and `teacher-dashboard.html`.
- [ ] Complete the offline workflow using fictional lesson/student data.
- [ ] Run automated tests from `backend/`: `python -m unittest discover -s tests -v`.

## 3. Live provider test (optional; requires private credentials)
- [ ] Open `ai-readiness.html` and check configuration status.
- [ ] Sign in as a teacher and run the chat provider validation.
- [ ] Use a short recording you have permission to process; compare the transcript with the recording.
- [ ] Check every generated MCQ against the lecture, including correct answer and explanation.
- [ ] Do not publish an unreviewed AI draft.

A configuration indicator is not proof that a provider works. A passing chat test confirms only basic connectivity and a small JSON response. Speech quality requires a separate real audio test.

## 4. Small supervised pilot
- [ ] Obtain school/teacher approval before collecting any real classroom information.
- [ ] Explain what data is processed and obtain appropriate consent.
- [ ] Prefer fictional or de-identified sample data for the first demonstration.
- [ ] Ask one teacher to review a small set of generated questions before students use them.
- [ ] Record issues: language mismatch, inaccurate transcript, ambiguous questions, incorrect answer keys, usability problems.
- [ ] Do not use prototype analytics for grading or high-stakes decisions.

## 5. Before any public/production deployment
- [ ] Deploy behind HTTPS with a properly configured reverse proxy.
- [ ] Use a managed secret store; rotate `APP_SECRET` and provider credentials if exposed.
- [ ] Add rate limiting, abuse protection, monitoring, secure token/session lifecycle and account recovery.
- [ ] Define privacy notice, consent, retention/deletion policy and access controls for student data.
- [ ] Set up encrypted backups and test restoration.
- [ ] Review file-upload security, storage permissions and provider data-processing terms.
- [ ] Run independent security and privacy reviews.

## Known limitations
- The automated test suite mocks AI and transcription; it does not verify external provider uptime or educational correctness.
- Browser-based offline tools store data locally and do not synchronize across devices.
- Script-based language checks cannot judge fluency, factual accuracy or pedagogical quality.
- This is a competition/development prototype, not a certified learning-management system.
