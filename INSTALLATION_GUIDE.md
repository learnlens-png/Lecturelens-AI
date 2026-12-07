# LectureLens AI v1.9 — Installation Guide

## Offline showcase (recommended for judges)
1. Extract the complete ZIP.
2. Open `frontend/showcase.html` in a modern browser.
3. Use the sample demo and offline modules linked from the showcase.

These offline modules do not require Python, an API key or internet access after extraction. If a browser restricts local file imports, serve the frontend folder with `python -m http.server 8001` and open `http://127.0.0.1:8001/showcase.html`.

## Local integrated app (Windows)
1. Install Python 3.10+.
2. Run `scripts\\start_windows.bat`.
3. On first run, edit `backend\\.env`; set a unique `APP_SECRET` with at least 32 characters. Add provider variables only if testing live AI/audio.
4. Run the batch file again. It opens local API and frontend terminal windows.
5. Open `http://127.0.0.1:8001/showcase.html` and API health at `http://127.0.0.1:8000/health`.

## Local integrated app (macOS/Linux)
1. Install Python 3.10+.
2. Run `bash scripts/start_unix.sh`.
3. On first run, edit `backend/.env`; set a unique `APP_SECRET` with at least 32 characters. Add provider variables only if testing live AI/audio.
4. Run the script again. Stop the services with Ctrl+C.

The helper scripts create a virtual environment and install dependencies. The backend loads `backend/.env` automatically. Existing environment variables take precedence over values in that file.

## Private provider configuration
- `APP_SECRET`: unique random secret, at least 32 characters.
- `LLM_API_KEY`: provider key, stored only on the backend.
- `LLM_BASE_URL`: compatible API base URL (default is the OpenAI-compatible endpoint).
- `LLM_MODEL`: chat model supported by the provider.
- `STT_MODEL`: transcription model supported by the provider.
- `FRONTEND_ORIGINS`: comma-separated allowed frontend origins.

Never paste provider credentials into ChatGPT, frontend code, public repositories, screenshots or judge-facing files. Restart the backend after editing `.env`.

## Validation
Run from `backend/`:

```bash
python -m unittest discover -s tests -v
```

Tests mock external AI and transcription calls. A provider configuration indicator is not a successful live test. Use `frontend/ai-readiness.html` for the teacher-only chat connectivity check and compare a consented short audio transcript manually.

## Important limits
This is a competition/development prototype. Before any public classroom deployment, complete the privacy/security items in `PILOT_AND_DEPLOYMENT_CHECKLIST_v1.9.md`, including HTTPS, rate limiting, session lifecycle, data retention, consent, backups and independent review. Use fictional data for public demonstrations.
