# Engineering Course Design Skill

A skill package for artificial intelligence (AI) agents. It leads an instructor, step by step, through designing a new course or redesigning an existing one.

It covers learning objectives, prior knowledge, assessments, rubrics and feedback, a syllabus, active learning activities, and lesson plans. It is written for engineering courses and also works for other college courses.

The agent leads the work. You decide. No step's work is saved until you approve it.

## Who it is for

- Instructors: professors, lecturers, and anyone else who teaches a college course.
- You need no background in teaching theory. The skill explains each teaching term in plain words.
- You need an AI app that can install skills. This page has steps for the Claude desktop app and for Claude Code.

## Two ways to start

| You want | Use | What happens |
|---|---|---|
| A whole course, new or redesigned | `engineering-course-design`, the full-course skill | A short setup, then every step in order, from learning objectives to lesson plans. |
| One part only | One of the six single skills, for example `learning-objectives-design` | That part alone, saved as one file. |

## Quick start in the Claude desktop app

1. Open **Customize**, then **Plugins**.
2. Select **Add**, then **Add marketplace**, then **Add from a repository**.
3. Enter `KediYan/engineering-course-design-skill`.
4. Install the plugin named "Engineering course design skill".
5. In a new chat, type `/engineering-course-design` and say what you want, for example "I want to design a new course."
6. Answer the setup questions: topic, audience, class size, prerequisites, duration and calendar, and where to keep the course folder.
7. At each step, approve, change, or add. Approved work is saved in your course folder.
8. Stop when you like. A new chat picks up from the saved files.

For one part only, type the name of a single skill in step 5, for example `/learning-objectives-design`.

## Install in Claude Code

Run these two commands in Claude Code:

```text
/plugin marketplace add KediYan/engineering-course-design-skill
/plugin install engineering-course-design-skill@engineering-course-design-skill
```

Then type `/` and pick a skill.

## How it works

The full-course skill works by backward design, in three stages: first what students should be able to do by the end of the course, then how you and the students will know that they can, then what happens in each session. A session is one class meeting.

```mermaid
flowchart LR
    subgraph SETUP["Setup"]
        direction TB
        S0["Step 0: Start or pick up"] --> S1["Step 1: Course facts and calendar<br/>Course_Context.md"]
    end
    subgraph ST1["Stage 1: Desired results"]
        direction TB
        S2["Step 2: Learning objectives<br/>Learning_Objectives.md"]
    end
    subgraph ST2["Stage 2: Evidence"]
        direction TB
        S3["Step 3: Prior knowledge<br/>Prior_Knowledge.md"] --> S4["Step 4: Assessments<br/>Assessments.md"]
        S4 --> S5["Step 5: Rubrics and feedback<br/>Rubrics_n_Feedback.md"]
    end
    subgraph ST3["Stage 3: Learning plan"]
        direction TB
        S6["Step 6: Session list and syllabus<br/>Course_Context.md and Syllabus.md"] --> S7["Step 7: Activities for one session<br/>Active_Learning.md"]
        S7 --> S8["Step 8: Lesson plan for the same session<br/>Lesson_Planning.md"]
        S8 -->|next session| S7
    end
    SETUP --> ST1 --> ST2 --> ST3
```

- **One guide per step.** Each step from 2 to 5, and steps 7 and 8, follows its own written guide. The six guides are in `skills/engineering-course-design/references/`.
- **Checked before you see it.** The agent tests every draft against the guide's checklist first.
- **Your approval at each step.** You approve, change, or add. A step starts only when every step before it is approved.
- **Plain language.** Each teaching term is explained at first use.
- **Stop and continue.** The skill offers a pause after Stage 1, after Stage 2, and after each lesson plan.
- **Redesign.** For an existing course, the skill first lists your old materials. It tests them before it reuses them.

## The seven skills

| Skill | Use it for | Needs first | Saves |
|---|---|---|---|
| `engineering-course-design` | A whole course, new or redesigned | Nothing | The whole course folder |
| `learning-objectives-design` | Writing, improving, or checking the learning objectives of a course | Nothing | `Learning_Objectives.md` |
| `prior-knowledge-design` | What students must already know when the course starts, and how to check it | Learning objectives | `Prior_Knowledge.md` |
| `assessments-design` | Which quizzes, problem sets, exams, and projects to use, and when | Learning objectives | `Assessments.md` |
| `rubrics-and-feedback-design` | Rubrics, sample comments for graders, and a feedback plan | Learning objectives and at least one assignment or test | `Rubrics_n_Feedback.md` |
| `active-learning-design` | Activities for students to do during one class session | Learning objectives, and an assignment or test for each one | `Active_Learning.md` |
| `lesson-plan-design` | A lesson plan for one class session, in timed blocks | Learning objectives | `Lesson_Planning.md` |

A single skill takes what it needs in any form, as a file or as pasted text. If something it cannot work without is missing, it names the skill that makes it.

## The course folder

The full-course skill keeps one folder per course. The folder is yours. No skill of this package saves course work inside its own folder.

```text
your-course/
  Course_Context.md        course facts, calendar, session list, progress
  Learning_Objectives.md
  Prior_Knowledge.md
  Assessments.md
  Rubrics_n_Feedback.md
  Syllabus.md
  Active_Learning.md       activity plans, session by session
  Lesson_Planning.md       lesson plans, session by session
  User_Decisions.md        decisions you made, so that a settled question is not asked twice
```

Each file is created when its step is approved, and `User_Decisions.md` when its first line is due.

## Optional helpers

If your app can start a second agent, the full-course skill may propose a helper: a checker, a student reader, or a materials reader. It says which helper, why, and that a helper uses more of your plan. It calls one only after you say yes. Every step also works without helpers.

## What it does not do

- It makes lesson plans, not slides, lecture notes, or handouts. Each lesson plan lists what you still have to prepare.
- It plans assessments. It does not write the test questions or the assignments.
- It does not look up teaching materials on the web. It works from its guides and from the materials you give it.
- It does not decide for you. You approve every step.
- Its syllabus is for you, the instructor. You make your own version for students.

## Sources and credits

The six guides are built on the sources below. Each guide ends with its full reference list and a source map that says which section follows which source.

**Books and articles**

- Lovett, M. C., Bridges, M. W., DiPietro, M., Ambrose, S. A., & Norman, M. K. (2023). *How learning works: 8 research-based principles for smart teaching* (2nd ed.). Jossey-Bass.
- Felder, R. M., & Brent, R. (2016). *Teaching and learning STEM: A practical guide*. John Wiley & Sons.
- Cauley, K. M., & McMillan, J. H. (2010). Formative assessment techniques to support student motivation and achievement. *The Clearing House, 83*(1), 1-6. <https://doi.org/10.1080/00098650903267784>
- Wiliam, D. (2011). What is assessment for learning? *Studies in Educational Evaluation, 37*(1), 3-14. <https://doi.org/10.1016/j.stueduc.2011.03.001>

**Web pages and handouts**

- Iowa State University, Center for Excellence in Learning and Teaching (CELT). [*Bloom's taxonomy*](https://celt.iastate.edu/prepare-and-teach/design-your-course/blooms-taxonomy/).
- Heer, R. [*A model of learning objectives: Based on A taxonomy for learning, teaching, and assessing: A revision of Bloom's taxonomy of educational objectives*](https://iastate.box.com/s/z0otio95lflaii1l2ro3h42kp8q6fdmm) (handout). CELT, Iowa State University. Licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0).
- Iowa State University, CELT. (2026). [*Using Bloom's to plan instruction: Verbs and outcomes based on Bloom's revised taxonomy*](https://iastate.box.com/s/ay7k59zwd6tnkavuubwhjidb44qpyvr6) (handout). Licensed under Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0).
- University of Connecticut, Center for Excellence in Teaching and Learning. [*50 classroom assessment techniques (CATS)*](https://cetl.uconn.edu/resources/teaching-and-learning-assessment/teaching-and-learning-assessment-overview/50-assessment-techniques/).
- University of Washington, Teaching@UW. [*Creating assessments*](https://teaching.washington.edu/course-design/assessment/creating-assessments/), [*Rubrics*](https://teaching.washington.edu/course-design/assessment/rubrics/), [*Teaching the first day of class*](https://teaching.washington.edu/engaging-students/teaching-the-first-day-of-class/), and [*Promoting attendance and participation*](https://teaching.washington.edu/engaging-students/participation/).
- Milkova, S. [*Strategies for effective lesson planning*](https://crlt.umich.edu/gsis/p2_5). Center for Research on Learning and Teaching, University of Michigan.
- Gonzalez, J. (2016). [*6 powerful learning strategies you MUST share with students*](https://www.cultofpedagogy.com/learning-strategies/). Cult of Pedagogy.
- Gonzalez, J. (2015). [*The big list of class discussion strategies*](https://www.cultofpedagogy.com/speaking-listening-techniques/). Cult of Pedagogy.
- Persaud, C. (2026). *9 pedagogical approaches for higher ed explained [Plus: 40+ free strategies to motivate students]*. Top Hat. <https://tophat.com/blog/pedagogy/>
- Social Psychology Network. [*The jigsaw classroom*](https://www.jigsaw.org/).

**Cited through other sources, not consulted directly**

- Anderson, L. W., & Krathwohl, D. R. (Eds.). (2001). *A taxonomy for learning, teaching, and assessing: A revision of Bloom's taxonomy of educational objectives* (Complete ed.). Longman. Used as cited in the two Iowa State handouts.
- Mager, R. F. (1997). *Preparing instructional objectives: A critical tool in the development of effective instruction* (3rd ed.). Center for Effective Performance. Used through the summary [*Techniques and Methods of Performance Objectives*](https://mason.gmu.edu/~ndabbagh/cehdclass/Resources/IDKB/objective_formats.htm).
- Angelo & Cross. (1993). *Classroom assessment techniques*. Jossey-Bass. The University of Connecticut page credits its list to these authors.

**Unpublished**

- Course slides, "Rubrics & Feedback," "Active Learning," and "Lesson Planning" (unpublished).

The level definitions, knowledge types, and verb lists in Section 3 of `Learning_Objectives_guide.md` are adapted from the two Iowa State handouts, which remain under their Creative Commons licenses. Five single skills repeat the level and knowledge-type definitions.

## Author and license

- Author: Kedi Yan
- License: to be set

## For agents and maintainers

`AGENTS.md` is the front door for agents. It also holds the rules for changing this package.
