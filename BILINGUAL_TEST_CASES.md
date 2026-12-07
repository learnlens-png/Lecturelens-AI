# Bilingual Test Cases — LectureLens AI

Use short, teacher-approved sample lectures. Do not upload private student data or recordings without appropriate permission.

## Bengali sample

**Title:** কোষ পরিচিতি  
**Language:** Bengali (`bn`)  
**Transcript:** কোষ হলো জীবের গঠন ও কাজের একক। উদ্ভিদ কোষে কোষপ্রাচীর থাকে।  
**Objectives:**
1. কোষকে জীবের গঠন ও কাজের একক হিসেবে ব্যাখ্যা করতে পারবে।
2. উদ্ভিদ কোষের কোষপ্রাচীর শনাক্ত করতে পারবে।

**Expected checks:**
- Question, four options and explanation are in Bengali.
- Each question is grounded in the supplied transcript.
- Correct answer index is between 0 and 3.
- Teacher can edit and approve before publishing.

## English sample

**Title:** Cell Basics  
**Language:** English (`en`)  
**Transcript:** The cell is the basic unit of life. All living things are made of cells.  
**Objectives:**
1. Explain the cell as the basic unit of life.
2. Identify that living things are made of cells.

**Expected checks:**
- Question, four options and explanation are in English.
- Each question is grounded in the supplied transcript.
- Correct answer index is between 0 and 3.
- Teacher can edit and approve before publishing.

## Manual reviewer rubric

Rate each generated question from 1 (poor) to 5 (strong):
- Transcript relevance
- Objective alignment
- One clearly best answer
- Plausible but unambiguous distractors
- Language clarity and grammar
- Explanation matches the source lecture

Record rejected questions and why they were rejected. Do not claim factual accuracy based only on automated language checks.
