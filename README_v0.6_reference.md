# LectureLens AI v0.6

A runnable prototype for teacher/student accounts, classroom management, lecture transcript storage, audio transcription, AI lecture-coverage analysis, AI MCQ drafting, student quizzes, and aggregate class analytics.

## Run
1. Install Python 3.10+.
2. `cd backend`
3. `python -m venv .venv` and activate it.
4. `pip install -r requirements.txt`
5. Copy `.env.example` to `.env` and export its values in your terminal/hosting platform.
6. Run `uvicorn app.main:app --reload`.
7. In another terminal: `cd frontend && python -m http.server 8001`
8. Set `API='http://127.0.0.1:8000'` at the top of `frontend/app.js`, and set `FRONTEND_ORIGIN=http://127.0.0.1:8001` in the backend environment. Open http://127.0.0.1:8001.

API docs: http://127.0.0.1:8000/docs

## AI configuration
Set `LLM_API_KEY`, `LLM_MODEL`, and optionally `LLM_BASE_URL`. Audio uses `STT_MODEL` (default `whisper-1`). The configured provider must support OpenAI-compatible `/chat/completions` JSON mode and `/audio/transcriptions`.

## v0.6 additions
- Teacher-only audio transcription (MP3/M4A/WAV/WEBM/OGG; 20 MB default limit)
- Audio transcript inserted into editable lecture transcript field
- Visual learning-objective coverage report with evidence excerpts and confidence
- Bengali lecture → Bengali MCQs/options/explanations; English lecture → English assessment content
- Teacher approval required before publishing AI quiz drafts

## Safety, privacy and limits
This is a development prototype, not production-ready student information software. API calls cannot be live-tested without provider credentials. Audio is processed in memory and is not stored by this application; teachers must review transcripts. Transcript coverage is not a measure of teaching quality or actual student understanding. Student individual marks are private; teacher analytics are aggregate only. Production deployment needs HTTPS, security review, rate limits, robust session management, database backups, and retention controls. Obtain appropriate consent before recording lessons.
