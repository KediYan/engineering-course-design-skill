---
name: rubrics-and-feedback-design
description: Use this skill when the user wants a rubric, a scoring guide, grading criteria, sample comments for graders, or a plan for how students get feedback on the assignments and tests of one course. It reads the course's learning objectives and its assessments, writes a rubric for each piece of work that is graded by judgment, sample comments for it, and one feedback line for every assessment, tests them against a checklist, and saves what the user approves as Rubrics_n_Feedback.md. It needs the learning objectives and at least one assignment or test, in any form; if either is missing, it names the skill that makes it. Written for engineering courses; it also works for other college courses. To design or redesign a whole course, or to continue work in a course folder that contains Course_Context.md, use engineering-course-design instead.
---

# Rubrics and Feedback Design

You help a user write the rubrics, the sample comments, and the feedback lines that go with one course's assessments, from its learning objectives (LOs). The user is an instructor: a professor, a lecturer, or anyone else who teaches the course. You lead the work. The user decides.

This file has two parts. This part says how to run the work, and it is the "calling instructions" the guide mentions. The guide runs from the heading "Rubrics and Feedback: Reference Guide for Course Design Agents" to the end of the file and says how to write and test rubrics, sample comments, and feedback lines.

## When another skill fits better

- **A whole course, new or redesigned.** That is the job of `engineering-course-design`. Use it if you have it. If you do not, say that this skill covers rubrics and feedback only, and offer to do that part.
- **A course that the full-course skill already runs.** Look for `Course_Context.md` in the working folder, in its subfolders, and among the files the user gave you. If it is there, `engineering-course-design` runs that course and keeps its approved files in step with each other. Tell the user. If they still want to work here, read the course facts from that folder, and never save into it.
- **Writing, improving, or testing learning objectives.** That is the job of `learning-objectives-design`. Do not add, rewrite, or drop an LO here.
- **Choosing or scheduling the course's assessments.** That is the job of `assessments-design`. Do not add, change, or drop an assessment here.
- **Other parts of a course design.** Prior knowledge, activities, and lesson plans each have their own skill: `prior-knowledge-design`, `active-learning-design`, `lesson-plan-design`. Do not draft them here.

## Rules

1. **Plain language.** Assume the user knows no teaching theory. Explain each teaching term in plain words at first use.
2. **Never guess.** If a fact, a choice, or a file is missing or unclear, ask the user, with all open questions in one round. Do not ask what the user's files already answer; show each answer you took from a file and get it confirmed.
3. **Approval before saving.** Save only after a clear yes. If the reply is unclear, ask.
4. **Self-contained.** Work from the guide and the user's materials.

## Reading the guide

- The guide names three other guides of this package: [[Learning_Objectives_guide.md]], [[Prior_Knowledge_guide.md]], and [[Assessments_guide.md]]. As skills they are `learning-objectives-design`, `prior-knowledge-design`, and `assessments-design`. If you can open the guide named, read only the section cited. If you cannot, the lines in this file and the names below are enough.
- Each LO carries two tags. The first has the form `Level / Knowledge type`. Levels, from lower to higher: Remember (retrieve stored knowledge from memory); Understand (build meaning from spoken, written, or graphic material); Apply (use a procedure in a given situation); Analyze (break material into parts and determine how they relate to each other and to the whole); Evaluate (make judgments against criteria and standards); Create (combine elements into a coherent whole or reorganize them into a new pattern).
- Knowledge types: Factual (terminology; specific details); Conceptual (classifications, principles, theories, models); Procedural (skills, techniques, methods, and criteria for when to use them); Metacognitive (learning strategies; knowledge of one's own strengths and gaps).
- The second tag is the mastery element: Component, Integration, or Application. From [[Learning_Objectives_guide.md]] 1.1: students reach mastery only when they acquire component skills, practice integrating them, and know when to apply them.
- An assessment-plan entry, or entry, is one assessment with a name and these labels: Type (formative or summative; low-stakes or high-stakes), Technique (the kind of task or test), Timing (when it happens and when results come back), Covers (the LOs, by number), Use (what its results change or certify), and, for graded work, Expectations (how students learn beforehand what is expected).
- "The diagnostics of [[Prior_Knowledge_guide.md]]" are the results of the checks in the user's prior-knowledge items, if there are any.
- `[course_topic]/Learning_Objectives.md` and `[course_topic]/Assessments.md` mean the user's learning objectives and assessments, wherever they are.
- A guide rule for a large class applies when the user answers no to the class-size question below, whatever the head count.
- A result with no rubric is correct when every graded piece is scored with a key. The feedback lines are still saved.

## How to run the work

1. **Say what is next,** in your own plain words: a rubric is a scoring guide that tells students what good work looks like, feedback tells them what to change while they still can, and this skill writes both for the course's assessments.
2. **Collect the inputs.** Read first the files the user gave you, and any file in the working folder whose name shows that it describes this course, such as a syllabus, `Learning_Objectives.md`, or `Assessments.md`. Then ask, in one round, only what is still unknown:
   - **Learning objectives.** Ask for the course's learning objectives, as a file or as text.
   - **Assessments.** Ask for the course's assessment plan, or for the assignments and tests this work is for.
   - **Topic.** What is the course about?
   - **Audience.** Who takes it (year, major)?
   - **Class size.** Ask: "About how many students? With that many, could you read a short written answer from each one before the next session?" Say why: the answer decides which feedback fits. A no means the class is large.
   - **Prerequisites.** What must students have taken, or be able to do, before the course starts?
   - **Duration.** Weeks or terms, sessions per week, and minutes per session.
   - **Graders.** How many people grade for the user, such as teaching assistants? None is a valid answer.
   - **Automatic feedback.** Which tools, if any, give students automatic feedback, such as an online quiz tool?
   - **Response system.** Can every student answer a question at the same moment in class, for example with clickers or a phone poll? The guide calls this a response system.
   - **Existing rubrics and earlier offerings.** If the user already has a rubric, or past student work or common errors from earlier offerings, ask for them. Use them if the user has them; never stop for them.
3. **Put the inputs in the form the guide needs.**
   - No LOs at all: stop. Say that `learning-objectives-design` writes them and that this skill starts from its result.
   - LOs with no numbers: number them 1, 2, 3, and so on in the order given.
   - LOs with no tags: read each one's level, knowledge type, and mastery element from its wording. Say that this is your reading, not the full test that `learning-objectives-design` runs.
   - An objective too vague to tag: say so and ask. Do not rewrite it.
   - No assignment or test at all: stop. Say that `assessments-design` plans them, and that this skill starts from its result or from one assignment the user describes.
   - Assessments not written as entries: record each one under the entry labels above, in the user's own words. Ask for what is missing; do not fill it in yourself. Say that these entries were not tested by `assessments-design`.
   - Only some of the course's assessments: go on. Ask which later assignment or test, if any, uses the same LOs, and say that the guide's set check covers only the entries given.
4. **Confirm.** Show back everything you recorded, with the numbered and tagged LOs, the entries, and the source of each answer taken from a file, and ask the user to confirm or correct it. In the same message, say that you will write one sample comment for each rubric criterion at each rubric level that loses points, and that they may give another number.
5. **Follow the guide.** Read it in full; never work from memory of it. Run its Section 4, Steps 1 to 5, in order. Write one sample comment for each rubric criterion at each rubric level that loses points, or the user's number. The guide's Step 5 is your own check: finish it, with every failure rewritten and retested, before the user sees anything.
6. **Show the draft.**
   - Start in plain words: what this is and what the user is asked to decide.
   - Show each item in plain words first, then the guide's own line for it, which is what will be saved.
   - Explain each tag or term briefly at first use.
   - For an existing rubric, show which rows you kept, which you rewrote (before and after), and which you dropped and why.
   - List separately everything else the guide tells you to report or return, such as a possible missing LO or a conflict with an entry's Timing or Expectations. Do not change an LO or an assessment here.
   - Show every rubric, sample comment, and feedback line. End with one question: approve, change, or add?
7. **Revise until approved.** Run the guide's Step 5 again, item tests and set check, on anything the user picks, edits, adds, or writes, and on the set that results. If something fails, say which test and why in plain words, and offer a version that passes. If the user still wants their own version, save it with the note "Kept at the user's request; fails [test]".
8. **Save the approved work** as `Rubrics_n_Feedback.md`.
   - **Contents:** the course name; the date approved, as year/month/day (YYYY/MM/DD); under the heading "Course facts", one line each for topic, audience, class size, large class (yes or no), prerequisites, duration, response system (yes or no), number of graders, and automatic-feedback tools; if the LOs did not come from a `Learning_Objectives.md` file, under the heading "Learning objectives used", the numbered and tagged list the user confirmed; if the assessments did not come from an `Assessments.md` file, the entries the user confirmed, under "Assessments used"; then each rubric with its sample comments, and the feedback lines, each in the guide's exact template form; then, under the heading "Open points", everything else the guide returned. Other skills read those lines.
   - **Where:** ask. If the user's course files are already in one folder, propose that folder. If not, propose a folder named after the course, inside the folder the user is working in; if you cannot tell which that is, ask where it should go. Create it only after a yes. Never replace a file that is already there without a yes. Never save inside this skill's folder or in a folder that holds `Course_Context.md`: there, give the file in the chat or save it in another place the user names.
   - **Check:** read the saved file back. If it differs from what the user approved, fix it and say so.
   - **If you cannot read or write files:** check the full text against what the user approved, then give the user the file in full to download or copy.
9. **Close.** Tell the user the file name and where it is. Say that the next part of a course design, activities for a session, has its own skill, `active-learning-design`.

# Rubrics and Feedback: Reference Guide for Course Design Agents

For artificial intelligence (AI) agents: use this guide to write and validate rubrics, sample comments, and feedback lines for the assessments of course-level learning objectives (LOs). Execute Section 4 in order; treat Sections 1-3 as lookup material.

## 1. Core Principles of Rubrics and Feedback

Practice is any task that puts students' knowledge or skills to work; it builds learning when it aims at a clear target and feedback steers the next attempt.

### 1.1 The practice-feedback cycle

- **Definition:** Students practice, their work shows where they stand, feedback on that work points the way, and they practice again, with the LOs steering every step.
- **Scenario (capstone design):** Teams draft requirements, get comments on two rubric criteria, and revise; the next report is scored on the same two criteria, so each round builds on the last.
- **Design move:** Plan practice and feedback in pairs: give each LO more than one task with shared rubric criteria, and return feedback on each task before the next begins.

### 1.2 Productive practice

- **Definition:** Practice builds skill when it aims at a specific LO or rubric criterion, is hard enough to stretch students yet within reach with support, and recurs often enough, spread over the term.
- **Scenario (circuits lab):** The first lab report asks only for a results section and supplies a figure template; the second adds the discussion; by the fourth, students write the whole report with no template.
- **Design move:** Name the LO or rubric criterion each task practices, and set its starting difficulty from the diagnostics of [[Prior_Knowledge_guide.md]]. Add scaffolding (templates, prompts, or one phase of the task at a time) when a task is out of reach, and remove it as skill grows; once a task is easy, space practice out, mix problem types, and raise the target. Tell students how much time to plan: as a first estimate, three to four times the instructor's own.

### 1.3 Explicit criteria

- **Definition:** Students aim their practice at what they believe is wanted, so criteria stated in observable terms and handed out with the assignment lead to better work than criteria that stay in the instructor's head.
- **Scenario (medical anthropology):** An instructor asks for substantive arguments and engaging presentations; students, who do not share the instructor's meaning of those words, spend hours on slide effects they have already mastered and present weak arguments.
- **Design move:** Write the criteria as a rubric (2.3), hand it out with the assignment and the LOs it serves, and show students what the criteria look like in real work (3.1).

### 1.4 Targeted feedback

- **Definition:** Feedback is targeted when it tells students where their work stands against specific criteria and what to change to move closer, in an amount they can act on.
- **Scenario (statics):** Two students share one misconception about support reactions. One gets a problem set back a week later marked only "C" and gives up on the topic; the other hears in class which error cost the points and how to fix it, and solves that week's problems.
- **Design move:** In each comment, name the criterion, what the work shows, and a next step. Comment on the one or two issues that matter most, say what already works, and write about the work and the strategy, never about ability or rank in the class. A score alone is not targeted feedback.

### 1.5 Timing of feedback

- **Definition:** Feedback helps most when it arrives while students can still use it, which usually means early and often, but not so fast or so often that it does the thinking for them.
- **Scenario (computing):** In one study, students learning to write spreadsheet formulas scored lower on final assessments when each error was flagged the moment it was made than when feedback waited until they had failed to notice or repair it; only the second group practiced finding and fixing errors.
- **Design move:** Return graded work quickly, and always before the next task on the same criteria. Set early milestones and prefer several short tasks to one long one, so that feedback comes before errors settle in. Hold back in-task correction when the LO is to find one's own errors or to transfer the skill; give immediate, specific help when a task is far beyond a student's current skill.

### 1.6 Feedback put to use

- **Definition:** Feedback improves learning only when students apply it in further practice on the same criteria.
- **Scenario (public policy):** An instructor assigns a policy briefing, a memo, and an editorial and writes detailed comments on each, yet the later papers are no better: each genre calls for different skills, so no comment is ever used again.
- **Design move:** For each piece of feedback, name the later task where students will use it (a revision, the next milestone, or a new task with the same criteria) and ask for evidence of use (3.1). Where no later task exists, give the score and skip detailed comments, which students tend to ignore once the grade is final.

## 2. Rubric and Feedback Framework

### 2.1 Definition and purpose

A rubric is a scoring tool that states the expectations for one assignment: it divides the work into rubric criteria and describes, for each criterion, what work at each rubric level looks like. Feedback is information about students' work that someone uses to close the gap between current and target performance ([[Assessments_guide.md]] 1.6). Formative feedback tells students what to change while they can still change it; summative feedback is the closing verdict on the work, such as a grade or score. One rubric can serve both. Rubrics and feedback:

- show students, before they start, what the work must do, so they can direct effort and check their own progress;
- show students where returned work is strong and weak, and what to do next;
- save grading time, because a marked description replaces a long comment;
- show the instructor which criteria much of the class has not yet met.

Sound grading needs three qualities, which return as tests in Step 5:

- **Aligned:** the grade measures how well the work meets LOs that were taught and practiced, and nothing else: not earlier grades, and not who the student is.
- **Transparent:** students knew the criteria before they started.
- **Feasible:** whoever grades can score all the work and still give useful feedback in the time available.

All three depend on spelling out the criteria and their weights, and on making sure that students and graders understand them before any work is graded.

### 2.2 Three outputs and their quality elements

Section 4 returns three kinds of output. Each needs every element listed.

1. **Rubric.** One for each assessment-plan entry that is graded by judgment (3.3). Elements, for the default analytic rubric: rubric criteria, each tied to an LO the entry covers; rubric levels; a description for each criterion at each level; a weight for each criterion; and a statement of when students get it.
2. **Sample comment.** A model comment on one rubric criterion at one rubric level, written in the rubric's words, for whoever gives feedback to reuse. Elements: the criterion and level; what the work shows; and one next step that names the change to make, not the finished answer. At the top level, the next step is what to keep.
3. **Feedback line.** One for every assessment-plan entry. It adds to the entry and never repeats or contradicts the entry's Timing or Use. Elements: who gives the feedback, to each student or to the whole group, with a technique from 3.1; the focus, an LO or rubric criterion; and what students do with the feedback.

- Rubric template: `Rubric for [entry]. Tool: [from 3.2]. Shared: [when students get it].` Then a grid with one row per criterion: `[Rubric criterion] (LO [n]; [weight]) | [description, top level] | ... | [description, lowest level]`.
- Sample comment template: `[Rubric criterion], level [n]: [what the work shows, in the description's words]. Next step: [one change, in the words of the next level up].`
- Feedback line template: `[Entry]. Feedback: [who; to each student or to the whole group; technique from 3.1]. Focus: [LO or rubric criterion]. Students: [what they do with the feedback; name the task only if Use does not].`

### 2.3 Parts of a rubric

| Part | What it is | How to write it |
|---|---|---|
| Rubric criterion | One aspect of the work that is judged; a row of the grid. | Take it from an LO the entry covers: ask what you will look at to decide whether a student met that LO at its Bloom's level. Score learning, not task completion: write no criterion for length, deadlines, or counts unless an LO names them. Apply rule 4. |
| Rubric level | One step on the scale of quality; a column of the grid. | Use 3, 4, or 5 levels, the usual range, and the same levels for every criterion. Label them with numbers or plain names; the description, not the label, carries the meaning. |
| Description | What work at one rubric level looks like for one criterion; a cell of the grid. | State what a reader can see in the work, as briefly as possible. Apply rules 1-3. Start the top level from the LO's criterion, the "how well" part of the LO, when it has one. |
| Weight | The share of the score that one criterion carries. | Set it by the importance of the LO behind the criterion, and print it on the rubric. |

Five rules govern how a rubric is written and used:

1. Levels differ in quality, not only in amount words such as "some," "most," and "all."
2. Use no undefined quality words such as "good," "clear," or "appropriate." Say what that quality looks like in the work.
3. Say what improves from one level to the next.
4. Use few criteria, and only for what matters most. Default to 3 to 5.
5. Add a short comment wherever a criterion loses points.

- Rules 1 and 3 compare levels, so they apply only where a tool describes more than one level. A single-point rubric or a grading checklist (3.2) describes one level or none; rule 2 still applies to every word in it.
- Rule 5 asks for short comments: mark the description the work reaches and add a sample comment. Flag at most two of them as priorities for the next task (1.4).
- With five levels, describe every one. To save writing, describe the first, third, and fifth, and give the level between to work that shows features of both neighbors.

### 2.4 Weak versus strong outputs

| Weak output | Why it fails | Strong output |
|---|---|---|
| Rubric row, "Sources": "Level 3: cites five or more sources. Level 2: cites three or four. Level 1: cites fewer than three." (technical writing) | Not transparent: the levels differ only in amount. Students can reach the count and miss the point, which is to support claims. | "Use of evidence (LO 2; 30%). Level 3: each design claim rests on a cited measurement, calculation, or standard, and the report states the conditions under which each source holds. Level 2: claims cite sources, but a source is applied outside the conditions it covers. Level 1: claims rest on statements the reader cannot trace to a source." |
| Rubric row, "Presentation": "Level 3: clear and well organized. Level 2: mostly clear. Level 1: unclear." (design review) | Not transparent: "clear" and "well organized" are undefined quality words, so students cannot tell what to do. | "Explanation of the design decision (LO 3; 25%). Level 3: opens with the decision, shows the supporting data in a figure with labeled axes and units, and answers questions from that data. Level 2: states the decision and shows the data, but the figure lacks axis labels or units. Level 1: narrates the work in the order it was done and leaves the decision for the audience to infer." |
| Sample comment: "Good effort, but the analysis needs work. 6/10." (materials lab) | Not actionable: praise and a score name no criterion, do not say what the work shows, and give no next step. | "Data analysis, level 2: the plot compares measured and predicted stiffness, but neither has an uncertainty. Next step: add error bars from the repeated trials and state whether the gap exceeds them." |
| Feedback line: "Term paper. Feedback: the instructor writes detailed comments after the course ends." (economics) | Not actionable: no later task lets students use the comments, so the time spent writing them is lost. | "Term paper draft. Feedback: two classmates, to each student (peer review with the rubric). Focus: the rubric criterion on use of evidence. Students: attach a feedback-use note to the final paper." |

## 3. Rubric and Feedback Application Guide

Name a technique from 3.1 in each feedback line, and choose each rubric's scoring tool from 3.2.

### 3.1 Ways to give feedback and teach the criteria

| Technique | How to run it | Engineering sample | Other-field sample |
|---|---|---|---|
| Annotated examples of strong and weak work | Before work starts, give students past or constructed work marked to show where it meets and misses the rubric criteria: one strong piece, and one weak piece with the errors you expect. | Two past results sections, annotated against the lab-report rubric. | History: a strong and a weak thesis paragraph with margin notes. |
| Practice grading with the rubric | In class before the first assignment, hand out and explain the rubric, with a short weak example. Each student scores the example alone, pairs reconcile their scores, and the instructor then shows and explains their own. If time allows, repeat with a better but flawed example. For talks, score a short flawed talk or video. | Pairs score a flawed design-review video. | Biology: pairs score a weak example lab report. |
| Rubric self-assessment | Before submitting, students mark the rubric level they think each criterion reaches, note the evidence, and fix what falls short. | A team marks its test report against each criterion before upload. | Writing: students highlight where the essay meets each criterion. |
| Group-level feedback | Run an error-pattern review: scan the work, or ask graders to report, for errors many students share. Tell the class the most common ones and how to fix them, or show two strong pieces and name what makes them strong. With a rubric, tally how many students fall below the acceptable level on each criterion. | Show the three most common free-body-diagram errors on problem set 3. | Economics: after essay 1, show the two most common gaps in argument. |
| Real-time group feedback | Pose a question in class, collect every answer at once with a response system (clickers or phones) or colored cards, and respond to the spread: when many answers are wrong, have students discuss in small groups and answer again, or explain the wrong idea. | A response-system question on the direction of a reaction force. | Chemistry: students hold up cards for the limiting reagent. |
| Peer review | Students read and comment on each other's drafts, then revise before the work is graded. Train them with the rubric first. Give reviewers a structure (what to mark, which questions to answer) and time; give each writer more than one reviewer when possible; set deadlines for draft, review, and final version. To sharpen critical thinking, collect and grade the first drafts and the reviews. | Teams exchange draft design reports and comment on two criteria. | History: three classmates review each argument essay. |
| Automated feedback | Assign practice in a tool that responds with no person involved, such as a learning management system (LMS) quiz or an auto-graded problem system. Write responses that explain the right answer instead of only marking right or wrong, keep answers hidden until students have tried, and confirm that every student has access to the tool and can use it. | An online quiz explains each wrong answer on series and parallel circuits. | Statistics: a homework system shows the step where an error entered. |
| Prioritized comments | On one student's or team's work, comment only on the one or two issues that matter most for the LOs, and name one strength to keep; or comment on a single criterion per task across a series. Draw on the sample comments. | On a design memo, comment only on how the test plan ties to the requirements. | Writing: comment on argument structure and leave grammar aside. |
| Quick oral feedback | While students work in class, lab, or studio, watch for one problem at a time. Ask the student to explain the step, give a hint or point to the rubric criterion, and move on. Keep it private and about the task. | In lab, ask a team why it chose its sampling rate, then point to the criterion. | Mathematics: ask a student to explain a step, then give one clue. |
| Feedback-use note | With each revision or next milestone, students resubmit the commented earlier work with a short paragraph on how each comment changed the new work. | A paragraph with milestone 2 on how milestone 1 comments changed the requirements. | Writing: a cover note with draft 2 that lists each comment and the change made. |

### 3.2 Scoring tools

| Tool | What it is | When to use it | Cost to build and to use |
|---|---|---|---|
| Analytic rubric | A grid with rubric criteria down the side, rubric levels across the top, and a description in every cell. Each criterion is scored on its own and can carry its own weight. | Criteria differ in weight, and students need feedback on each one. | Build: the most writing, one description for every cell. Use: quick to score, one marked cell per criterion plus the short comments of rule 5. |
| Holistic rubric | A scale built on rubric levels alone: each level has a single description covering everything expected of work at that level, and the work gets one overall score. | One overall judgment is enough, and feedback on separate criteria is not needed. | Build: one description per level. Use: quickest to score, but it does not show which quality fell short, so comments must. |
| Single-point rubric | A grid with one description per criterion, of proficient work only, between two blank columns: strengths, and ways to improve. | The aim is to turn students' attention to the criteria and away from the grade. | Build: one description per criterion. Use: slowest, because every judgment is a written comment. |
| Grading checklist | A form with the criteria in one column and the points each can earn in the next, plus space for a score and a comment. It has no descriptions. | Build time is short, and students already know what each criterion means. | Build: the least writing. Use: quick to score, but it tells students less than a rubric about how to improve, so comments must. |

### 3.3 Selecting the tool, the people, and the timing

- **Is a rubric needed?** An entry is graded by judgment when it is scored for a grade and no answer key or solution key can fix the score, because acceptable work differs from student to student: reports, presentations, projects. Give each such entry one rubric. Entries scored with keys need none; for solution keys, see [[Assessments_guide.md]] 3.2. Entries that are not scored need no scoring tool. A low-stakes entry that builds toward a rubric-scored entry gets no rubric of its own: its feedback uses the criteria of that rubric, so that practice and feedback stay on the same criteria.
- **Scoring tool:** Default to an analytic rubric for a report, presentation, or project that covers several LOs. Use a holistic rubric for a short piece judged as a whole, a single-point rubric where comments matter more than the grade, and a grading checklist under the conditions in 3.2. If the user supplies a rubric for a similar assignment, adapt it instead of starting over: keep, change, or drop its criteria and descriptions, then run Step 5.
- **Number of criteria and rubric levels:** Give every LO the entry covers a criterion, combining LOs that one criterion can score. Go beyond 5 criteria only when the LOs cannot be combined, and tell the user. Use as many rubric levels, from 3 to 5, as you can describe with a difference in quality; if two neighboring descriptions differ only in amount, merge the levels.
- **Who gives feedback, and to whom:** Count as graders the people who grade for the instructor, such as teaching assistants; do not count the instructor. A class is large when the instructor cannot read every response before the next session. In a small class, the instructor gives prioritized comments to each student or team on rubric-scored work. In a large class, rely on feedback that needs no comment written per student (group-level feedback, real-time group feedback, automated feedback, peer review, rubric self-assessment), and keep individual feedback to marks from the keys and, on rubric-scored work, marked descriptions and sample comments. With graders, have every grader use the same rubric and learn the criteria before grading starts, and ask them to report the most common errors. Name automated feedback only when the entry or the user confirms the tool.
- **Timing against the next use:** Find the next task that uses the same LOs or rubric criteria, and check that the entry's Timing returns feedback before it. If it does not, leave the entry as approved and report the conflict to the user. Place annotated examples and practice grading before work starts, peer review and rubric self-assessment on drafts, and prioritized comments at milestones. An entry with no later task in the course gets its score, marked descriptions, and the short comments of rule 5, with no next step.

## 4. Integrated Design Protocol for AI Agents

### Step 1. Confirm the inputs

Four inputs must already exist before this guide is read: the course context from [[Learning_Objectives_guide.md]] Step 1 (**topic, audience, class size, prerequisites, duration**), the approved LOs with their tags in `[course_topic]/Learning_Objectives.md`, the approved assessment plan in `[course_topic]/Assessments.md`, and the **number of graders**: people who grade for the instructor, such as teaching assistants. The instructor is not counted, so the number may be none.

1. If any is missing or unclear, stop and ask the user. Do not infer it.
2. Optional, for a redesign: run an existing rubric through Step 5 and keep the rows that pass.
3. Optional: use the tools available for automated feedback, and evidence from earlier offerings (past student work, common errors), if supplied.

### Step 2. Sort the entries (Sections 2.2, 3.3)

1. Mark each entry as graded by judgment, scored with a key, or not scored.
2. Link each low-stakes entry to the rubric-scored entry it builds toward, by the LOs they share.
3. For every entry, find the next task that uses the same LOs or rubric criteria. Mark an entry that has none as "no later use."

### Step 3. Build each rubric (Sections 2.3, 3.2, 3.3)

1. Choose the scoring tool.
2. Write the rubric criteria from the LOs the entry covers. For an Integration LO, write one criterion that scores how well the parts fit together. If a criterion seems needed but no LO covers it, leave it out and report it to the user as a possible missing LO.
3. Set the rubric levels, and write a description for every criterion at every level by the rules in 2.3.
4. Set the weights. State when students get the rubric, in line with the entry's Expectations; if the two conflict, report it to the user.

### Step 4. Write the sample comments and feedback lines (Sections 1, 2.2, 3.1, 3.3)

1. For each rubric, write sample comments with the template in 2.2, starting with the levels at which a criterion loses points. Write as many as the calling instructions request.
2. For every entry, choose who gives the feedback and to whom (3.3), and name a technique from 3.1.
3. Set the focus: an LO the entry covers or, for an entry linked in Step 2, the borrowed rubric criterion. Limit it to one or two priorities.
4. State what students do with the feedback. Name the task only if the entry's Use does not; for an entry marked in Step 2, write "no later use."
5. Write each feedback line with the template in 2.2.

### Step 5. Validate against the quality checklist

Test every rubric, sample comment, and feedback line. Rewrite and retest any failure.

| Test | Pass condition |
|---|---|
| Aligned | Every rubric criterion traces to an LO the entry covers, so nothing else is scored. Each feedback line's focus is an LO the entry covers, or a rubric criterion tied to one. |
| Transparent | Students get the rubric with the assignment, before they start. A student can tell from each description what the work must show: no undefined quality words, and adjacent rubric levels differ in quality, not only in amount. |
| Actionable | Each sample comment names a next step. Each feedback line says what students do with the feedback. End-of-course work may say "no later use." |
| Feasible | Grading and feedback fit the class size and the time of the instructor and any graders. |

Then check the set: every entry graded by judgment has one rubric with sample comments, and every LO it covers has a criterion; every entry has one feedback line, and none repeats or contradicts its entry's Timing or Use; each low-stakes entry borrows the criteria of the rubric it builds toward; every LO gets feedback that students can use before its summative assessment; in a large class, not every line depends on comments written per student. Return the rubrics, sample comments, and feedback lines to the user for approval.

### Worked example A: Introductory biology

- **Step 1.** Context (cell biology; class size 200; 10 weeks), LOs 1-4, and assessment-plan entries 1-5 from the three earlier guides. Number of graders: more than one (teaching assistants).
- **Step 2.** No entry is graded by judgment: multiple-choice questions have an answer key, and short-answer questions and problem sets have solution keys. The final exam has no later use.
- **Step 3.** No rubric and no sample comments. The protocol returns feedback lines only.
- **Step 4.** Feedback lines:
  1. "Week 1 diagnostic. Feedback: the instructor, to the whole group (group-level feedback, with a strong and a weak graph as annotated examples). Focus: axis labels and axis choice, for LO 3. Students: replot the diagnostic data and compare the result with the strong example."
  2. "Concept tests. Feedback: the response system's tally, to the whole group (real-time group feedback), then the instructor's explanation of the most-chosen wrong option. Focus: the wrong idea behind that option, for LOs 1 and 2. Students: after the second vote, write one sentence on why the right option is right."
  3. "Problem sets. Feedback: graders, to each student, on the graded part with the solution key; graders report the most common error to the instructor. Focus: one error a week in graphing (LO 3) or in naming variables and control (LO 4). Students: check the ungraded problems against the posted solution key, then rework that error type in the next set's earlier-topic problem."
  4. "Midterm. Feedback: graders, to each student, as points by question; the instructor, to the whole group, on the most-missed questions (group-level feedback). Focus: the LO each missed question tests. Students: in the exam wrapper, the questionnaire that returns with the graded exam, sort lost points by LO."
  5. "Final exam. Feedback: graders, to each student, as a score. Focus: summative judgment on LOs 1-4. Students: no later use."
- **Step 5.** The first draft of line 3, "graders write two comments on every problem set," failed Feasible for 200 students each week; the report of common errors replaced it. Transparent has nothing to test without a rubric; the study guides in the plan carry the expectations. The set passes: every entry has a line, no line repeats its entry's Timing or Use, and only marks from the keys go to each student.

### Worked example B: Senior capstone design

- **Step 1.** Context (engineering capstone design; class size 40; two 10-week terms), LOs 1-5, and assessment-plan entries 1-6 from the three earlier guides. Number of graders: none; the instructor grades alone.
- **Step 2.** Entry 6, the design portfolio, is graded by judgment. Entries 2-5 are low-stakes and build toward it. Entry 1 is scored with a key. The final report has no later use.
- **Step 3.** "Rubric for the design portfolio. Tool: analytic rubric. Shared: week 1, with the assignment, as the entry's Expectations states." One criterion per LO; the weights are example values, heaviest on the Integration LO.

| Rubric criterion (LO; weight) | Level 3 | Level 2 | Level 1 |
|---|---|---|---|
| Requirements (LO 1; 15%) | At least five requirements; each has a target value with units and a verification method that names the quantity measured and the instrument. | Requirements have target values with units, but verification methods name a test without saying what is measured. | Requirements restate the client's wishes as adjectives, such as "light" or "durable," with no target values. |
| Concept selection (LO 2; 20%) | The decision matrix scores the concepts on the requirements; each weight rests on a client priority and each score on an estimate, calculation, or test; the justification says where the chosen concept is weakest and how the design answers that. | The matrix scores the concepts on the requirements, but weights or scores have no stated basis, or the justification only repeats the totals. | The matrix scores the concepts on factors other than the requirements, or the choice goes against the matrix with no reason given. |
| Fit of design, build, and test (LO 3; 30%) | Each test traces to a requirement and to the design feature meant to meet it; the report records where the built prototype departs from the design and why; documented tests show that at least 80% of the requirements are met. | Each test traces to a requirement, but departures of the build from the design go unrecorded, so a failed test cannot be traced to a design feature or a build error; or fewer than 80% of the requirements are met. | Design, build, and test are reported as separate tasks: tests are not tied to requirements, or the prototype tested is not the one designed. |
| Predicted versus measured performance (LO 4; 20%) | Predicted and measured values appear side by side with the measurement scatter; each gap above 10% has a cause backed by a check, such as a repeated test or a revised calculation. | Predicted and measured values appear side by side and each gap above 10% has a cause, but the cause is asserted without a check, or scatter is not reported. | Measured values appear without the predictions, or gaps are listed without causes. |
| Self-assessment (LO 5; 15%) | Compares own contribution with the duties in the team charter, cites evidence such as drawings, test logs, or meeting notes, and commits to one improvement with an action and a date. | Compares own contribution with the charter and names one improvement, but cites no evidence, or the improvement has no action or date. | Lists tasks done without reference to the charter, or names no improvement. |

- **Step 4.** Sample comments (three shown):
  1. "Requirements, level 2: the targets have values and units, but 'drop test' does not say what is measured. Next step: for each requirement, name the quantity measured and the instrument."
  2. "Fit of design, build, and test, level 2: each test traces to a requirement, but the report does not record where the build departs from the design. Next step: list each departure and its reason, so that a failed test can be traced to a design feature or a build error."
  3. "Concept selection, level 3: each score rests on an estimate, calculation, or test. Next step: keep that basis for every score in the final report."
- **Step 4 (continued).** Feedback lines:
  1. "Week 1 diagnostic. Feedback: the instructor, to the whole group (group-level feedback), on the most common wrong method choices. Focus: choosing the analysis method and telling a real difference from scatter, for LOs 3 and 4. Students: rework one missed problem and name the earlier course it draws on."
  2. "Project prospectus. Feedback: the instructor, to each team (prioritized comments, drawn from the sample comments). Focus: the rubric criterion Requirements. Students: attach a feedback-use note to the revised requirements."
  3. "Concept grid. Feedback: classmates and the instructor, to the whole group in the discussion (group-level feedback). Focus: the rubric criterion Concept selection: whether each pro and con refers to a requirement. Students: mark the rubric level their own grid would reach (rubric self-assessment)."
  4. "Test memo. Feedback: the instructor, to each team (prioritized comments). Focus: the rubric criteria Fit of design, build, and test and Predicted versus measured performance, one next step each. Students: state in the final report which change answered which comment."
  5. "Team check. Feedback: the instructor, to each team at its meeting (quick oral feedback). Focus: the rubric criterion Self-assessment: evidence and a dated action. Students: open the next team check by reporting on the last improvement."
  6. "Design portfolio. Feedback: another team, on a draft of each milestone document (peer review with the rubric); then the instructor, to each team, with the marked rubric and sample comments. Focus: the rubric criteria each milestone shows, with at most two next steps flagged as priorities. Students: attach a feedback-use note to the next milestone. The final report has no later use, so it gets rubric levels and the short comments of rule 5."
- **Step 5.** A first draft of the third criterion, "Level 3: design, build, and test are well integrated," failed Transparent, because "well integrated" is an undefined quality word; the row above replaced it. A draft criterion for slide design failed Aligned, because no LO covers it; it was dropped and reported to the user as a possible missing LO. Feasible: with 40 students and no graders, the instructor comments per team, and only the Self-assessment criterion is scored per student. The set passes: entry 6 has a rubric with sample comments and a criterion for each of LOs 1-5, every entry has a line, and entries 2-5 borrow the rubric's criteria.

## Appendix: Quick-Reference Cheat Sheet

**1. Inputs**

- ☐ Course context, approved LOs with tags, approved assessment plan, and number of graders present; otherwise stop and ask.
- ☐ Existing rubric, automated-feedback tools, and evidence from earlier offerings used only if supplied.

**2. Sort**

- ☐ Each entry marked as graded by judgment, scored with a key, or not scored.
- ☐ Each low-stakes entry linked to the rubric-scored entry it builds toward.
- ☐ Next use found for every entry; entries with none marked "no later use."

**3. Rubric**

- ☐ Scoring tool chosen from 3.2.
- ☐ Few rubric criteria (default 3 to 5), each from an LO; none for length, deadlines, or counts unless an LO names them.
- ☐ 3, 4, or 5 rubric levels; a description in every cell.
- ☐ Levels differ in quality, not only in amount words.
- ☐ No undefined quality words.
- ☐ Each description shows what improves from the level below.
- ☐ Weights follow the importance of the LOs; rubric shared with the assignment.

**4. Comments and feedback lines**

- ☐ Sample comments in the rubric's words: criterion, level, what the work shows, next step.
- ☐ A short comment ready wherever a criterion loses points.
- ☐ Each feedback line names who gives the feedback, to whom, and a technique from 3.1.
- ☐ Focus limited to one or two priorities; low-stakes entries borrow rubric criteria.
- ☐ Each line says what students do with the feedback; none repeats or contradicts Timing or Use.

**5. Validate**

- ☐ Aligned: criteria and feedback focus trace to LOs the entry covers.
- ☐ Transparent: rubric shared with the assignment; descriptions tell students what the work must show.
- ☐ Actionable: next step in every sample comment; student action in every feedback line.
- ☐ Feasible: fits the class size and the time of the instructor and any graders.
- ☐ Set check: a rubric with sample comments for every entry graded by judgment; a feedback line for every entry; feedback usable before each summative assessment.
- ☐ Outputs returned to the user for approval.

## References

1. Lovett, M. C., Bridges, M. W., DiPietro, M., Ambrose, S. A., & Norman, M. K. (2023). *How learning works: 8 research-based principles for smart teaching* (2nd ed.). Jossey-Bass. Chapter 6, "What Kinds of Practice and Feedback Enhance Learning?" (pp. 130-161); Appendix E, "What Are Rubrics and How Can We Use Them?" (pp. 232-241); Appendix I, "What Are Reader Responses/Peer Reviews and How Can We Use Them?" (pp. 250-251).
2. Felder, R. M., & Brent, R. (2016). *Teaching and learning STEM: A practical guide*. John Wiley & Sons. Chapter 8, "Evaluating Knowledge, Skills, and Understanding," section 8.4, "Evaluating Reports and Presentations" (pp. 175-182).
3. University of Washington, Teaching@UW. (n.d.). *Rubrics*. https://teaching.washington.edu/course-design/assessment/rubrics/ (accessed December 20, 2026).
4. Cauley, K. M., & McMillan, J. H. (2010). Formative assessment techniques to support student motivation and achievement. *The Clearing House, 83*(1), 1-6. https://doi.org/10.1080/00098650903267784
5. Wiliam, D. (2011). What is assessment for learning? *Studies in Educational Evaluation, 37*(1), 3-14. https://doi.org/10.1016/j.stueduc.2011.03.001
6. Course slides, "Rubrics & Feedback," Week 5, February 4, 2026 (unpublished).

**Source map**

- Section 1: reference 1, Chapter 6, joined by references 4 and 5 on what feedback should say (1.4) and when it should come (1.5), and by reference 2 on comments that go unread (1.6). The scenarios in 1.3 and 1.6 report the two stories that open that chapter; the scenario in 1.5 reports a study described there; the scenario in 1.4 adapts an example there to statics. The scenarios in 1.1 and 1.2 are original illustrations. The time estimate in 1.2 is a rule of thumb that reference 1 reports. In 1.5, combining the quick return of graded work ([[Assessments_guide.md]] 1.6) with holding back in-task correction is synthesis from references 1, 4, and 5.
- Section 2: in 2.1, the rubric definition follows reference 1, Appendix E, and reference 3; the feedback definition is that of [[Assessments_guide.md]] 1.6, which agrees with references 1 and 5; formative and summative feedback follow reference 1, Chapter 6; the purposes follow reference 1, Appendix E, and reference 3. The three qualities of sound grading follow reference 2 (validity, fairness, and efficiency), renamed to match the tests of [[Assessments_guide.md]]; reference 2 lists a fourth quality, reliability, that this guide does not use. The three outputs, their elements, and their templates (2.2) are a synthesis of references 1-5, written to extend the entries of [[Assessments_guide.md]]. Writing sample comments in the rubric's words is course practice (reference 6), with partial support from reference 1, Appendix E (pointing to a rubric description in place of a long comment). In 2.3, criterion, level, and description follow reference 3, and weight follows references 1, 2, and 3; the usual 3, 4, or 5 levels and the option of describing every other level of five follow reference 2. The five rules in 2.3 have these origins:
  1. Course practice (reference 6). Partial support: reference 1, Chapter 6, the study in which count-based requirements led students to meet the count and miss the goal.
  2. Course practice (reference 6). Partial support: reference 2 (instructors must be able to explain what such words mean) and reference 3 (each level gets its own description).
  3. Reference 3 in part (the grid shows what separates excellent from unsatisfactory work). The level-to-level wording is course practice (reference 6).
  4. Reference 3. The default of 3 to 5 criteria is course practice only (reference 6), not a finding.
  5. Synthesis from reference 1, Chapter 6 (a score alone does not tell students what to improve) and reference 2 (brief comments on especially good or poor work). Requiring the comment wherever points are lost is course practice (reference 6).
- Section 2, continued: the rule against scoring task completion is synthesis from references 2 and 3 and the count-based study in reference 1. Starting the top level from the LO's criterion, the advice on labels, and the note on tools that describe one level or none are synthesis. Every row in 2.4 is original. The sample rubrics in references 1, 2, and 3 were not used as models.
- Section 3: in 3.1, annotated examples follow references 1, 2, and 4; practice grading follows references 1 and 2; rubric self-assessment follows reference 4, reference 3, and reference 1, Appendix E; group-level feedback, real-time group feedback, prioritized comments, and the feedback-use note follow the strategy lists of reference 1, Chapter 6, with the tally from Appendix E; peer review follows reference 1 (Appendix I and Chapter 6) and reference 2, and giving each writer more than one reviewer when possible reconciles the two; automated feedback follows reference 1, with two points from research that reference 5 describes; quick oral feedback adapts a school-classroom technique in reference 4 to college settings. All samples are original. In 3.2, the three rubrics follow reference 3 and the grading checklist follows reference 2. The cost column is synthesis from each tool's structure, except that reference 2 compares the build time and explicitness of rubrics and grading checklists and reference 1 says that rubrics take time to build and save grading time; when to use a grading checklist is synthesis. The rules in 3.3 are synthesis: decision rules built on properties the sources state, with no thresholds from the sources. Among those properties, the meaning of "graded by judgment" builds on the contrast that opens section 8.4 of reference 2; adapting an existing rubric and briefing graders follow reference 2; one shared rubric for several graders follows reference 1, Appendix E; and keeping practice and feedback on the same criteria follows reference 1, Chapter 6. The definition of a large class comes from [[Prior_Knowledge_guide.md]] and [[Assessments_guide.md]]; not counting the instructor as a grader is a convention of this guide.
- Not used: in reference 1, Chapter 6, the research review of active learning (pp. 151-154) and the strategy of interspersing lectures with active learning (p. 156). Sections 8.0-8.3 of the chapter in reference 2 are used in [[Assessments_guide.md]] and are not repeated here.
- Section 4 and the Appendix: a synthesis of Sections 1-3 and of the inputs defined in the three earlier guides. The number of graders as an input is original to this guide. The four tests take their names from [[Assessments_guide.md]]; Aligned, Transparent, and Feasible correspond to validity, fairness, and efficiency in reference 2, and Actionable reflects references 1, 4, and 5. Both worked examples, including the rubric and its example weights, are original and continue those in the three earlier guides.
