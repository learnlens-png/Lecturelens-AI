# LectureLens AI v2.4 — Role dashboard quiz links

## What changed
- Teacher accounts now have a direct Smart MCQ Lab link from their dashboard and class management view.
- Student accounts now have a direct Student Quiz link from their dashboard.
- Student dashboard explains that a teacher-approved quiz JSON file must currently be shared and loaded manually.
- Existing Smart MCQ Lab and Student Quiz Mode are reused; no claim is made that they are already connected to a cloud database.

## How to try it
1. Open `frontend/index.html` in the same browser profile used for the demo.
2. Sign in as a Teacher and open **Smart MCQ Lab**.
3. Add lesson notes, draft questions, edit them, check them, and approve only questions whose answers you have verified.
4. Export the approved quiz pack as a JSON file.
5. Sign out and sign in as a Student in the same browser profile.
6. Open **Student Quiz**, choose the JSON file shared by the teacher, take the quiz, and view the result.

## Important limitations
- This is still a local browser demo. Accounts and demo data stay in that browser profile; they are not a secure online service.
- The MCQ draft helper is rule-based, not a live AI model. Teacher review is required.
- Quiz pack transfer is manual JSON export/import. Automatic publishing from teacher to student accounts is not implemented yet.
- Audio transcription and AI comparison of a real lecture recording against the lesson plan are not implemented yet. Do not present the current prototype as having completed automatic audio analysis.
