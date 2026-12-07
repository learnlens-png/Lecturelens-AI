# LectureLens AI v2.5 — Online Demo Deployment

## What this release does
- Serves the frontend and FastAPI backend from one website origin.
- Uses the hosted `/api/...` routes automatically (no localhost API URL on the public site).
- Keeps teacher/student accounts and class/lesson/quiz APIs on the server.
- Keeps AI credentials server-side; never paste an API key into frontend files.

## Beginner deployment (Render)
1. Create a GitHub account and a new **private** repository named `lecturelens-ai-demo`.
2. Upload the contents of this project folder to the repository (the `render.yaml` must be at repository root).
3. Create a Render account and choose **New → Blueprint**. Connect the repository and approve the blueprint.
4. Wait for the service to finish deploying. Open the `onrender.com` URL shown by Render.
5. Register a test Teacher account, create a class, then register a test Student account and join using the class code.

## Important limitations of the free hosted demo
- Render free web services can sleep, and their local filesystem is ephemeral. The SQLite database in this free blueprint can be reset after a restart/redeploy. Use fake demo accounts and sample lesson content only. Do not use real student personal information.
- This is a competition prototype, not a production school platform. For durable shared data, configure a managed database (PostgreSQL) before inviting real users.
- The free deployment does not automatically configure paid AI services. Without server-side `LLM_API_KEY`, `LLM_MODEL`, and `STT_MODEL`, lecture transcription and true AI analysis remain unavailable.
- To enable AI later, add those variables in Render's Environment settings. Keep the key private. Provider usage may cost money.
- The browser-only demo stores data in one browser and is not shared online. For the hosted website, use Server Mode; do not select Browser Demo.

## Local test
From the project root:
```bash
pip install -r backend/requirements.txt
export APP_SECRET="replace-with-a-random-secret-of-at-least-32-characters"
export DATABASE_PATH="./lecturelens.db"
uvicorn backend.app.main:app --reload --port 8000
```
Then open http://127.0.0.1:8000. On Windows PowerShell, set variables with `$env:APP_SECRET=...` and `$env:DATABASE_PATH=...`.

## Security and privacy checklist before real use
- Replace SQLite with managed PostgreSQL and configure automated backups.
- Add rate limiting, email verification, password reset, audit logs, and privacy/consent notices.
- Obtain consent before recording or uploading classroom audio.
- Do not upload identifiable student voices or personal data to an AI provider without appropriate permission.
- Test Bengali transcription and coverage results with a teacher; all generated analysis and MCQs require teacher review.
