# LectureLens AI — Judges Quick Start (v2.0)

## 30-second introduction
LectureLens AI is a bilingual educational prototype designed to help teachers turn lecture material into reviewable learning resources. Its workflow connects lesson review, question drafting, student practice and descriptive class feedback. Bengali and English content are handled with language-aware validation, and teacher review remains a required checkpoint.

## Recommended 5-minute demonstration

| Time | Show | Say |
|---|---|---|
| 0:00–0:40 | `frontend/showcase.html` | Explain the classroom problem and the intended workflow. |
| 0:40–1:20 | `frontend/demo.html` | Walk through the prepared illustrative lecture-to-learning example. State that it is sample data. |
| 1:20–2:10 | `frontend/offline.html` | Edit a transcript or lesson detail and show JSON backup/export. |
| 2:10–3:00 | `frontend/smart-mcq.html` | Draft questions from notes, inspect language, options and explanations, then approve only after review. |
| 3:00–3:50 | `frontend/quiz-mode.html` | Import the approved quiz JSON and complete a short student attempt. |
| 3:50–4:40 | `frontend/teacher-dashboard.html` | Import fictional result JSON files and show summary/CSV export. |
| 4:40–5:00 | `frontend/ai-readiness.html` or this page | Explain live-provider requirements and current validation limits honestly. |

## What to prepare before judges arrive
1. Extract the ZIP on the presentation laptop.
2. Open `frontend/judges.html` in a modern browser, or open `frontend/showcase.html` if using the regular showcase.
3. Prepare a short Bengali lecture note and a short English lecture note.
4. In Smart MCQ Lab, create and approve one small quiz pack; save the JSON file.
5. Complete the quiz once with fictional student details and export at least two result JSON files.
6. Import those result files into Teacher Dashboard and confirm that the CSV export works.
7. Keep the original ZIP and a second copy of the demo JSON files as backup.
8. Turn off notifications and close unrelated tabs. Use fictional names and data.

## Important distinction
- `demo.html` is a prepared illustrative walkthrough; it does not prove that live AI processed the displayed example.
- Offline MCQ drafting is rule-based/extractive. It is not the live language model.
- The integrated audio-to-quiz backend requires a compatible provider, credentials configured privately on the backend, and a real test recording.
- Automated tests use mocked provider responses. Passing them does not establish transcription accuracy, factual correctness, classroom effectiveness or production security.

## If the internet or AI provider fails
Continue with the offline workflow. Explain that the offline workspace, MCQ lab, quiz and dashboard demonstrate the product workflow without requiring a provider. Do not describe the fallback as live AI.

## Likely judge questions
**What is innovative?** The prototype connects a bilingual lecture review pipeline with teacher-approved assessment, learner practice and class-level descriptive feedback in one workflow.

**How do you handle Bengali?** The project includes Bengali/English language selection and script-level mismatch checks. These checks are a guardrail, not a full measure of translation quality or factual accuracy.

**Does it work offline?** The editing, rule-based MCQ lab, quiz and dashboard can be demonstrated offline in a browser. Speech recognition and live AI generation need a configured online provider.

**Can teachers trust every generated question?** No automated system should be treated as infallible. The prototype requires teacher review before publishing; the teacher should verify the source, correct answer and explanation.

**Has it been tested with real classrooms?** Do not claim a classroom pilot unless one has actually been conducted with consent and documented results. Current automated tests are software workflow tests using mocked provider responses.

**Is it production-ready?** No. It is a competition/development prototype. Production use needs stronger authentication, privacy and consent processes, secure deployment, monitoring, backups, retention controls and independent security review.

## Presenter closing
LectureLens AI demonstrates a responsible workflow from lecture material to teacher-reviewed practice. The next research step is a small, consent-based pilot comparing transcript quality, question quality and teacher editing effort across Bengali and English lessons.
