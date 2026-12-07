# LectureLens AI — Judges' Demo Guide (v1.7)

## Recommended 5–7 minute presentation

1. **Start at `frontend/showcase.html`**. Explain the problem: lecture content is difficult to turn into reviewed practice and useful feedback.
2. **Open `frontend/demo.html`** for the prepared illustrative walkthrough. State that its content is sample data.
3. **Open `frontend/offline.html`**. Edit a lesson title or transcript, then save and export a JSON backup.
4. **Open `frontend/smart-mcq.html`**. Use the lesson notes, draft questions, inspect every question and answer, run structural checks, approve only questions that you have checked, and export the quiz pack JSON.
5. **Open `frontend/quiz-mode.html`**. Enter a fictional student name/class, load the quiz pack, answer and submit. Export the result JSON.
6. Repeat the quiz with one or two different fictional students if you want a class comparison.
7. **Open `frontend/teacher-dashboard.html`**. Select all exported result JSON files together. Explain the class summary and export CSV.

## Optional live AI proof (only if already configured and tested)

Open `frontend/ai-readiness.html`, show the configuration status, and run the teacher-only chat provider test. Explain that this is a minimal connectivity check—not proof of correct MCQs or transcription quality. If no provider credentials are configured, skip this live section and present the offline prototype honestly.

## Prepare before judges arrive

- Extract the ZIP fully; do not run HTML pages from inside the ZIP viewer.
- Use a modern browser (Chrome, Edge or Firefox).
- Prepare one approved quiz pack JSON and at least two student result JSON files.
- Keep a copy of the sample lesson and backup JSON.
- Use fictional student names and avoid real personal data.
- Test the sequence once on the exact laptop/browser that will be used.
- Keep the ZIP as the deliverable; judges should see the running modules and documentation, not inspect source files unless they ask.

## Suggested explanation

“LectureLens AI connects lecture review, teacher-approved question creation, student practice and class-level feedback. Bengali and English content are considered in the workflow. The current offline demonstration proves the review and assessment workflow; provider-connected transcription and AI generation require separate live testing.”

## Important limitations to disclose

- The sample demo is illustrative, not live AI processing.
- Offline MCQ drafting is rule-based and must be reviewed by a teacher.
- Structural quality checks do not prove factual correctness.
- Offline student results are JSON files; the dashboard imports them locally. There is no automatic cross-device sync or authenticated identity in this offline workflow.
- The backend audio-to-quiz path requires compatible provider credentials. Do not claim live AI has been validated unless you have tested it with your own provider and representative audio.
- This is a competition/development prototype, not a production-ready school information system.
