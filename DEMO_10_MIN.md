# 10-minute live demonstration guide

## Demonstration objective

Show how ChatGPT can help an educator move from a real classroom need to an interactive learning prototype, then test, refine and validate it. The prebuilt Indices Explorer is the live fallback if internet speed or code generation time becomes an issue.

## Run of show

| Time | Presenter action | What the audience should notice |
|---|---|---|
| 0:00–1:00 | Explain the problem: students may memorise index laws without understanding why they work. Introduce the eight TWM components from the supplied framework. | Start with a real teaching need, not with a tool. |
| 1:00–2:00 | Ask ChatGPT to convert the Form 3 Indices standards and TWM framework into learning outcomes and activities. | Prompt engineering and instructional design. |
| 2:00–5:00 | Ask ChatGPT to build the mobile-first bilingual app. Show the generated Python question bank and the app structure. Open the prepared Indices Explorer if generation takes too long. | Vibe coding: turning a structured specification into a usable prototype. |
| 5:00–6:30 | Open the app, run the quick diagnostic, answer one question correctly and one incorrectly. Show the hint, feedback and explanation. | Functional interaction and automated assessment. |
| 6:30–8:30 | Ask ChatGPT to review one question or rule for mathematical errors and improve the content. Demonstrate the Thinking Lab, especially TWM.07 Critiquing or TWM.08 Improving. | Test, evaluate, refine and repeat. |
| 8:30–10:00 | Show the progress dashboard and explain the teacher validation checklist: mathematical accuracy, DSKP alignment, age appropriateness, language and privacy. | Human-in-the-loop approval before classroom use. |

## Live prompt 1 — instructional design

```text
Act as a KSSM Mathematics instructional designer. Use the supplied Form 3 Indices learning standards and the eight TWM components to design a bilingual learning pathway for students with different levels of readiness. For each activity, specify the learning objective, a sample question, the expected reasoning and feedback. Do not invent curriculum standards.
```

## Live prompt 2 — prototype development

```text
Act as a Python educational-app developer. Build a mobile-first bilingual Indices Explorer using PyScript so the Python logic runs in the browser and can be hosted as static files on GitHub Pages. Include a short diagnostic, three progressive practice zones, all eight TWM activities, answer checking, hints, explanations and local progress tracking. Use a separate question bank and pure-Python assessment logic. Return complete, runnable project files.
```

## Live prompt 3 — mathematical and functional review

```text
Act as a mathematics subject-matter reviewer and software tester. Audit the Indices Explorer question bank and app logic. Check every answer, distractor, worked explanation, index-law restriction, KSSM standard label, bilingual wording, diagnostic recommendation and progress calculation. Identify any ambiguity or more than one correct option. Suggest corrections and tests. Do not claim formal curriculum approval.
```

## Live prompt 4 — teacher validation

```text
Prepare a teacher validation checklist for Indices Explorer. Include curriculum coverage, mathematical accuracy, cognitive demand, all eight TWM components, language suitability, accessibility, student data privacy and classroom usability. Separate items that can be checked from the code from items that require a teacher or student pilot.
```

## Presenter talking point

> “ChatGPT is not replacing the mathematics teacher. It helps me structure the learning design, create a prototype and check possible weaknesses. I still verify the mathematics, curriculum alignment and suitability before students use it.”

## Backup plan

- Upload the project to GitHub before the session and keep the published Pages URL ready.
- Keep the ZIP and local copy available in case the live internet connection fails.
- If PyScript is slow to initialise, use a screen recording or open the preloaded app tab.
- Do not enter real student names or identifiable student data during the demonstration.
