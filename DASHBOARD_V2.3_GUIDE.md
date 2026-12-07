# LectureLens AI v2.3 — Role-based dashboards

## Browser Demo
Extract the complete ZIP. Keep every file in the `frontend` folder together, then open `frontend/index.html`. Select **Use browser-only demo mode**, choose **Register**, and create an account. Do not copy `index.html` by itself: it needs `style.css`, `app.js`, and `dashboard-v23.js` beside it. Demo records are stored in this browser's LocalStorage and are not synced online.

## Teacher dashboard
- Personal teacher landing dashboard after sign-in.
- Class creation and class join codes.
- Registered teacher directory with CSV export.
- Per-class student entry list with CSV export.
- Chapter/lesson tracker with completed, partially completed and not-started states.
- Per-objective coverage status: covered, partially covered, not covered.
- Add lesson title, objectives and lecture notes/transcript. Saved lesson content appears to enrolled students.

## Student dashboard
- Personal student landing dashboard after sign-in.
- Join a class with teacher's class code.
- View enrolled classes and teachers.
- Open and read teacher-provided lecture notes and learning objectives.

## Important limitations
- Browser Demo is a local showcase, not a public multi-user website. Accounts, classes, teacher/student lists and lesson records exist only in the same browser profile/device. Export CSV files for a portable copy.
- Do not use real passwords or sensitive personal data in demo mode. LocalStorage is not secure account storage.
- This demo's lesson status and objective coverage are teacher-entered. It does not claim AI has independently verified what was taught or what students understood.
- Audio transcription, AI-generated student-like questions, cross-device accounts and public online access still require the backend and deployment configuration. This package is not yet a hosted live website.
