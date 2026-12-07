# LectureLens AI — Project Overview

## Purpose
LectureLens AI is a bilingual educational prototype designed to help teachers turn lesson material into reviewed practice and inspect student quiz results.

## Main workflow
1. Lesson/audio input and transcript review (provider-connected backend path; credentials required for live AI processing).
2. Lesson editing and portable offline backup.
3. Draft MCQ authoring, structural checks and teacher approval.
4. Student quiz, feedback and individual result export.
5. Teacher import of multiple result reports, class summary and CSV export.

## Design principles
- Teacher review before a quiz is treated as approved.
- Bengali lesson content should retain Bengali question language in the bilingual workflow.
- Offline demo data remains local unless a user deliberately exports a file.
- Prototype capabilities and unvalidated AI claims must be clearly distinguished.

## Current status
The project contains a functional offline demonstration workflow and a development backend. The offline question drafting uses simple rule-based logic, not an offline language model. Real provider transcription and generation need credentialed tests and quality evaluation. Offline class analytics are based only on imported result files.

## Intended next validation
- Browser test the complete offline workflow on the presentation device.
- Test Bengali and English source lessons separately.
- Have subject teachers review generated/drafted questions for accuracy, clarity and curriculum fit.
- Test real audio with consent and suitable provider settings.
- Conduct privacy, security, accessibility and reliability reviews before any real classroom deployment.


## v1.7 provider validation
The backend exposes a configuration-only readiness report and a teacher-only minimal chat-provider connectivity test. The diagnostic does not expose secrets. Speech transcription must still be tested with a permitted recording and manually checked. Passing automated mocked tests does not validate external provider quality.
