# LectureLens AI v2.6 — Beginner next steps

## What this version adds
- `frontend/ai-studio.html`: a no-API-key lesson-analysis demonstration.
- It accepts a lesson title, learning objectives and a pasted transcript.
- It performs simple keyword matching, drafts teacher prompts for objectives with weak matches, and shows source-based discussion prompts.
- It can export a JSON demo report and print the report.

## Important honesty note
This is **not a live AI model**. It does not listen to or transcribe audio. Keyword matching is not reliable semantic analysis and cannot prove whether a teacher covered a concept. Draft prompts are not validated MCQs and must not be presented as AI-generated or factually verified. It is included so a beginner can demonstrate and test the intended workflow without an API key.

## How to open it
1. Extract the ZIP file.
2. Open the `LectureLens_AI_v1.0` folder.
3. Open `frontend`.
4. Double-click `ai-studio.html` in Chrome.
5. Press **Analyze lesson**. The sample is already filled in; no account or installation is needed.

## Public website status
The project includes `render.yaml`, a FastAPI backend and a deployment guide. A public URL cannot be created from this ZIP alone: the owner must authorize a hosting account and connect the source repository. Do not share passwords or API keys in chat. Until deployment is completed, use the local demo with fictional/sample content only.

## What requires a real AI provider later
- Audio transcription.
- Meaning-based objective coverage analysis.
- Generating 10–15 factual MCQs grounded in the transcript.
The v2.5 backend already contains provider-dependent endpoints for these workflows. Configure credentials only as private server environment variables after a provider account is created; never put a key in frontend HTML/JavaScript.
