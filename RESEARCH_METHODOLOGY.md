# Research & Evaluation Methodology

## Problem statement

Students may struggle to turn classroom lectures into organized revision material and practice questions. Teachers may also need a repeatable workflow for reviewing questions and understanding class-level quiz performance.

## Proposed solution

LectureLens AI is a bilingual lecture-to-learning workflow prototype. It supports lecture transcript input, objective coverage analysis, AI-drafted MCQs, teacher review, student quizzes and class-level result summaries. An offline workspace supports editing and portable backups.

## Evaluation questions

1. Can the workflow transform a supplied transcript into draft questions linked to learning objectives?
2. Does the system preserve the selected Bengali or English learner-facing language?
3. Can teachers inspect and approve content before students see it?
4. Can quiz results be summarized for a class?
5. What failure cases require human review?

## Suggested study design

- Select short, curriculum-aligned Bengali and English sample lectures.
- Have a subject teacher define learning objectives and prepare a reference question set.
- Generate draft questions with the same settings for each sample.
- Ask at least two reviewers, where feasible, to rate relevance, correctness, clarity, objective alignment and language quality using the rubric in `BILINGUAL_TEST_CASES.md`.
- Compare generated drafts with teacher-authored reference questions. Report reviewer agreement and the number of questions accepted, edited and rejected.
- Test the student quiz and teacher analytics workflow using synthetic demo accounts.
- Keep actual student data out of the competition demo unless permission and appropriate safeguards are in place.

## Metrics to report

- Objective coverage: objectives with usable evidence / total objectives.
- Question acceptance rate: questions accepted without major revision / questions reviewed.
- Major-edit rate and rejection rate.
- Language quality rating by reviewers.
- Quiz completion rate and score distribution in a controlled demo.
- Time required for a teacher to review and publish a quiz, measured during the pilot.

## Ethics and limitations

AI output can be incorrect, biased, incomplete or poorly phrased. A teacher must review questions and answer keys before publication. Do not use the tool as the sole basis for grading or high-stakes decisions. Obtain permission for any recorded lecture, protect account credentials, and use synthetic learner identities for public demonstrations.

No educational effectiveness result is claimed by this prototype until a real study has been conducted and documented.
