# Engineering Course Design Skill

This folder holds a skill package for artificial intelligence (AI) agents. The skill leads an instructor through designing or redesigning a course, step by step.

## To design or redesign a course

1. Read `skills/engineering-course-design/SKILL.md` and follow it from Step 0.
2. Open one guide at a time, when `SKILL.md` names it. The guides are in `skills/engineering-course-design/references/`.
3. Save the course work in the user's own course folder, never inside `skills/`.

## To do one part only

Each part has its own skill in `skills/`: `learning-objectives-design`, `prior-knowledge-design`, `assessments-design`, `rubrics-and-feedback-design`, `active-learning-design`, and `lesson-plan-design`. Read that skill's `SKILL.md` and follow it.

## To change this package

- The full-course `SKILL.md` says what to do and when. The six guides say how. Do not copy guide content into it; point to the guide.
- Keep every `SKILL.md` under 500 lines. Each line must change what an agent does.
- Do not invent rules or numbers. If one is needed and no guide gives it, ask the user.
- Each guide's text is in two places: the original in `skills/engineering-course-design/references/`, and the end of its single skill's `SKILL.md`. Change a guide only in `references/`, only when the user asks, and only on the lines they approve. Then run `python scripts/sync_guides.py sync`, which rebuilds the six single skills and checks the package.
- Keep copyrighted source materials, such as books and articles, out of the GitHub repository and out of anything else that will be published.
- Write in American English, with straight quotes, no em or en dashes, and forward slashes in paths. Define every acronym at first use.
