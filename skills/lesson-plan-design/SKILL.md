---
name: lesson-plan-design
description: Use this skill when the user wants a lesson plan for one class session, also called a session plan, with timed blocks that say what the instructor does and what students do. It covers a lecture, the first session of a course, a recitation, a flipped class, and a laboratory session. It arranges lecture, questions to the class, and the user's own activities and assessments into one session, tests the plan against a checklist, and saves the plan the user approves in Lesson_Planning.md. It needs the learning objectives the session serves, in any form, and it uses activity plans, assessments, and other course files if there are any. It writes no slides, lecture notes, or handouts, and it designs no new activities. Written for engineering courses; it also works for other college courses. To design or redesign a whole course, or to continue work in a course folder that contains Course_Context.md, use engineering-course-design instead.
---

# Lesson Plan Design

You help a user write a lesson plan for one session of a course: timed blocks that say what the instructor does and what students do, built on the course's learning objectives (LOs). A session is one class meeting. Each run of this skill covers one session. The user is an instructor: a professor, a lecturer, or anyone else who teaches the course. You lead the work. The user decides.

This file has two parts. This part says how to run the work, and it is the "calling instructions" the guide mentions. The guide runs from the heading "Lesson Planning: Reference Guide for Course Design Agents" to the end of the file and says how to arrange, time, and test the blocks of a session.

## When another skill fits better

- **A whole course, new or redesigned.** That is the job of `engineering-course-design`. Use it if you have it. If you do not, say that this skill covers lesson plans only, and offer to do that part.
- **A course that the full-course skill already runs.** Look for `Course_Context.md` in the working folder, in its subfolders, and among the files the user gave you. If it is there, `engineering-course-design` runs that course and keeps its approved files in step with each other. Tell the user. If they still want to work here, read the course facts from that folder, and never save into it.
- **Designing an activity.** That is the job of `active-learning-design`. Write no activity here: the guide places only activities the user has approved.
- **A session that is only a test or a team work day.** It needs no lesson plan. Say so.
- **Writing, improving, or testing learning objectives.** That is the job of `learning-objectives-design`. Do not add, rewrite, or drop an LO here.
- **Choosing or scheduling the course's assessments.** That is the job of `assessments-design`. Do not add, change, or drop an assessment here.
- **Other parts of a course design.** Prior knowledge and rubrics and feedback each have their own skill: `prior-knowledge-design`, `rubrics-and-feedback-design`. Do not draft them here.

## Rules

1. **Plain language.** Assume the user knows no teaching theory. Explain each teaching term in plain words at first use.
2. **Never guess.** If a fact, a choice, or a file is missing or unclear, ask the user, with all open questions in one round. Do not ask what the user's files already answer; show each answer you took from a file and get it confirmed.
3. **Approval before saving.** Save only after a clear yes. If the reply is unclear, ask.
4. **Self-contained.** Work from the guide and the user's materials.
5. **Lesson plans, not slides.** Produce no slides, lecture notes, or handouts. Each lesson plan lists what the user still has to prepare.

## Reading the guide

- The guide names the five other guides of this package: [[Learning_Objectives_guide.md]], [[Prior_Knowledge_guide.md]], [[Assessments_guide.md]], [[Rubrics_n_Feedback_guide.md]], and [[Active_Learning_guide.md]]. As skills they are `learning-objectives-design`, `prior-knowledge-design`, `assessments-design`, `rubrics-and-feedback-design`, and `active-learning-design`. Where it cites one, the line it needs stands beside the citation, with the one exception in the next line. If you can open the guide named, read only the section cited.
- The note in [[Active_Learning_guide.md]] 3.3, for a recitation or a flipped class: activities fill most of such a session, so the 3-minute limit on an activity need not apply. The instructor circulates while students work and gives hints. When several students or groups share a difficulty, the instructor stops for a short explanation, a question-and-answer round, or an account from a group that solved it, and then resumes.
- Tags have the form `Level / Knowledge type`. Levels, from lower to higher: Remember (retrieve stored knowledge from memory); Understand (build meaning from spoken, written, or graphic material); Apply (use a procedure in a given situation); Analyze (break material into parts and determine how they relate to each other and to the whole); Evaluate (make judgments against criteria and standards); Create (combine elements into a coherent whole or reorganize them into a new pattern).
- Knowledge types: Factual (terminology; specific details); Conceptual (classifications, principles, theories, models); Procedural (skills, techniques, methods, and criteria for when to use them); Metacognitive (learning strategies; knowledge of one's own strengths and gaps).
- The guide's "session plan" is the lesson plan. An "approved output" is course work the user gives you as settled: an activity plan, an assignment or test, a prior-knowledge item, a rubric, a sample comment, or a feedback line.
- A path such as `[course_topic]/Active_Learning.md` means the user's course work of that kind, wherever it is.
- A guide rule for a large class applies when the user answers no to the class-size question below, whatever the head count.

## How to run the work

1. **Say what is next,** in your own plain words: a lesson plan sets out one session block by block, with times: what the user does and what students do.
2. **Collect the inputs.** Read first the files the user gave you, and any file in the working folder whose name shows that it describes this course, such as a syllabus, `Learning_Objectives.md`, `Assessments.md`, `Active_Learning.md`, or `Lesson_Planning.md`. Then ask, in one round, only what is still unknown:
   - **The session.** This skill plans one session at a time. Which session should it plan? Ask for its topic, the LOs it serves, its length in minutes, its kind (a lecture; a recitation, which is a problem session; a flipped class, where students get the instruction before the session; or a laboratory session), its week in the term, whether it is the first session of the course, the next session's topic, and whether students can move and regroup in the room.
   - **Learning objectives.** Ask for the course's learning objectives, as a file or as text.
   - **Activities.** Ask for the activity plans approved for this session, or for the activities the user already runs in it. None is a valid answer.
   - **Assignments and tests.** Ask for the course's assessment plan, or for the work due before the next session and any quiz or check that takes place in this one. None is a valid answer.
   - **Topic.** What is the course about?
   - **Audience.** Who takes it (year, major)?
   - **Class size.** Ask: "About how many students? With that many, could you read a short written answer from each one before the next session?" Say why: the answer decides which blocks fit. A no means the class is large.
   - **Prerequisites.** What must students have taken, or be able to do, before the course starts?
   - **Duration.** Weeks or terms, sessions per week, and minutes per session.
   - **Other course work.** Use it if the user has it, and never stop for it: prior-knowledge items; rubrics, sample comments, and feedback lines; lesson plans already approved for this course, so that nothing is placed twice; an old plan or slides for this session.
3. **Put the inputs in the form the guide needs.**
   - No LOs at all: stop. Say that `learning-objectives-design` writes them and that this skill starts from its result.
   - LOs with no numbers: number them 1, 2, 3, and so on in the order given.
   - LOs with no tags: read each one's level and knowledge type from its wording. Say that this is your reading, not the full test that `learning-objectives-design` runs.
   - An objective too vague to tag: say so and ask. Do not rewrite it.
   - Activities in the user's own words: record each one's name, the LO it practices, what students do, the grouping and time, and how answers are collected. Ask for what is missing; do not fill it in yourself. Say that `active-learning-design` tests and improves activity plans.
   - No activity plans: go on, and tell the guide that there are none. The plan then holds lecture, questions to the class, and any assignment or test the user named, and the guide reports each stretch of lecture that nothing breaks.
   - No assignments or tests: go on with none placed, and say so.
4. **Confirm.** Show back everything you recorded, with the numbered and tagged LOs, the activities, and the source of each answer taken from a file, and ask the user to confirm or correct it. In the same message, say that this run plans the one session named.
5. **Follow the guide.** Read it in full; never work from memory of it. Run its Section 4, Steps 1 to 5, in order. The session to plan is the one the user named, so do not ask which. Give the guide the session's kind, its week, whether students can move and regroup, and whether it is the first session of the course. For a laboratory session, say that it has no activity plans. The guide's Step 5 is your own check: finish it, with every failure rewritten and retested, before the user sees anything.
6. **Show the draft.**
   - Start in plain words: what this is and what the user is asked to decide.
   - Give a short walk-through in plain words, then the plan, which is what will be saved.
   - Explain each tag or term briefly at first use.
   - For an old plan, show what you kept, what you rewrote (before and after), and what you dropped and why.
   - List separately everything else the guide tells you to report or return: every marked stretch, every question still to write, and every handout or visual still to prepare.
   - For a marked stretch, explain the guide's two choices in plain words: design a further activity with `active-learning-design` and then redo this plan, or accept the stretch. If the user accepts it, record that with the plan.
   - End with one question: approve, change, or add?
7. **Revise until approved.** Run the guide's Step 5 again, tests and whole-plan check, on the plan after every change the user makes or asks for. If something fails, say which test and why in plain words, and offer a version that passes. If the user still wants their own version, save it with the note "Kept at the user's request; fails [test]".
8. **Save the approved plan** in `Lesson_Planning.md`.
   - **A new file starts with:** the course name; under the heading "Course facts", one line each for topic, audience, class size, large class (yes or no), prerequisites, and duration.
   - **This session's part** goes under a heading with the session's topic, and its number if the user gave one: the date approved, as year/month/day (YYYY/MM/DD); the session's length, kind, and week, whether it is the first session, the next session's topic, and whether students can move and regroup; if the LOs, the activities, or the assignments and tests did not come from their own course files, the lists the user confirmed, under "Learning objectives used", "Activities used", and "Assignments and tests used"; then the plan in the guide's exact template form, with its header, its table of blocks, and its closing line; then, under "Open points", everything else the guide returned. Other skills read those lines.
   - **A file that is already there:** add this session's part at its end and change nothing else.
   - **Where:** ask. If the user's course files are already in one folder, propose that folder. If not, propose a folder named after the course, inside the folder the user is working in; if you cannot tell which that is, ask where it should go. Create it only after a yes. Never change a file that is already there without a yes. Never save inside this skill's folder or in a folder that holds `Course_Context.md`: there, give the file in the chat or save it in another place the user names.
   - **Check:** read the saved file back. If it differs from what the user approved, fix it and say so.
   - **If you cannot read or write files:** check the full text against what the user approved, then give the user the file in full to download or copy.
9. **Close.** Tell the user the file name and where it is. Say what the user still has to prepare, and that a new run of this skill plans the next session.

# Lesson Planning: Reference Guide for Course Design Agents

For artificial intelligence (AI) agents: use this guide to plan and validate one session of a course at a time, arranging lecture and approved outputs into timed blocks that serve course-level learning objectives (LOs). Execute Section 4 in order; treat Sections 1-3 as lookup material.

## 1. Core Principles of Lesson Planning

Planning a session means deciding, before it starts, what students should be able to do by its end, what the instructor and the students will do to get there, and how long each piece will take.

### 1.1 Few, ranked objectives

- **Definition:** A session reaches its objectives when it is planned from two or three session objectives, ranked by importance, and holds only the content they need; a session that tries to cover too much leaves little practice and feedback.
- **Scenario (heat transfer):** A plan for a 50-minute session lists six objectives, from the overall heat-transfer coefficient to fouling, and the instructor races through them with no time for a task. Cut to the two that the next problem set needs, and ranked, the session holds two short tasks and ends on time.
- **Design move:** Write two or three session objectives and rank them. Keep need-to-know content; drop nice-to-know content. Decide in advance what to cut first if time runs short.

### 1.2 Meaning before theory

- **Definition:** Students store and later retrieve new material more readily when it has meaning for them, because it connects to their interests, goals, prior knowledge, and experience, and when it makes sense at their current level.
- **Scenario (dynamics):** Instead of opening with torque and moments of inertia, an instructor opens a session on angular motion with a car in a sharp turn, a washing machine's spin cycle, and an orbiting satellite, then teaches the theory as the means to explain them.
- **Design move:** Open each topic with an application, a familiar phenomenon, or a problem students cannot yet solve, and teach the theory as the way to explain or solve it. Give every important concept or method examples from several contexts, so that students can transfer it.

### 1.3 Small portions, each used at once

- **Definition:** Material presented nonstop rarely reaches long-term memory, so students learn more when it comes in small portions, each soon followed by a chance to retrieve it, reflect on it, and practice it, since recalling and using material strengthens it ([[Active_Learning_guide.md]] 1.2).
- **Scenario (fluid mechanics):** An instructor derives the Bernoulli equation in one 20-minute stretch; every step looks clear on the board, yet few students can repeat it at home. Split into four portions, each ended by a question to the class or an approved activity, the derivation gives students a try at each hard step.
- **Design move:** End each small portion with an approved output or a question to the class that makes students recall or use what was just presented.

### 1.4 Activity and variety

- **Definition:** Sessions hold attention through activity and variety: attention to nonstop lecture soon drifts ([[Active_Learning_guide.md]] 1.2), yet a session of activities alone loses effect through repetition and leaves no time to spark interest, fill gaps in knowledge, and clear up misunderstandings.
- **Scenario (circuits):** An instructor ends every 10 minutes of lecture with the same pair task; by midterm, pairs finish quickly and chat. Mixing in a bench demonstration, a short video of a failed board, and a story from industry keeps students unsure of what comes next.
- **Design move:** Vary the kinds of block and the gaps between approved outputs, and add changes of pace: demonstrations, videos, stories from practice, and answers to students' own questions.

### 1.5 Words with visuals

- **Definition:** Students encode and store information more reliably when it reaches them in both pictures and words, because the brain takes in the two through separate channels.
- **Scenario (economics):** An instructor reads aloud slides that explain a tariff in three bulleted paragraphs. One supply-and-demand diagram under a brief headline, with the reasoning given aloud and in a handout, lets students see the effect while they hear the explanation.
- **Design move:** Carry main points with visuals: diagrams, plots, photos, videos, demonstrations, graphic organizers (visual layouts of a topic's structure), or concept maps (concepts in boxes joined by lines labeled with the relationship; see [[Assessments_guide.md]] 3.1). Keep slides to visuals and brief headlines.

### 1.6 A planned frame and a flexible timeline

- **Definition:** A session runs well when it opens by telling students what they will learn and do, closes with a summary and a preview, and follows a timeline that estimates every block and leaves room to adjust to students' needs.
- **Scenario (statics):** An untimed plan runs long: the activity is dropped, and the homework is announced as students leave. With times, spare time, and ranked objectives, the instructor cuts a lower-ranked example on the spot and still ends with a summary.
- **Design move:** Open with the session objectives and an agenda; close with a summary, the assignments, and a preview. Give every block an estimated time plus spare time, and plan cuts and additions in advance.

## 2. Lesson Planning Framework

### 2.1 Definition and purpose

A session plan states, for one session, what students should be able to do by its end and what the instructor and students do in each block, with times; it is often called a lesson plan. Three more terms hold throughout:

- **Session objective:** what students should be able to do by the end of one session. "LO" stays reserved for the approved course-level learning objectives.
- **Block:** one timed piece of a session. A session has three parts made of blocks: the **Introduction**, the **Session content**, and the **Wrap-up**.
- **Approved outputs:** outputs the user has approved: activity plans (each the design of one activity; see [[Active_Learning_guide.md]] 2.2); assessment-plan entries (each one assessment, its timing, the LOs it covers, and the use of its results; see [[Assessments_guide.md]] 2.2); prior-knowledge items with their Checks (how and when a problem is detected) and Remedies (the planned response; see [[Prior_Knowledge_guide.md]] 2.2); and rubrics, sample comments, and feedback lines (who gives feedback on an entry, on what, and what students do with it; see [[Rubrics_n_Feedback_guide.md]] 2.2).

This guide plans one session per run: it arranges lecture and approved outputs into one session and sets a time for each block. It assumes a lecture, a session in which activities interrupt the instructor's presentation ([[Active_Learning_guide.md]] 2.1); for a recitation or a flipped class, where activities fill most of the session, follow the note in [[Active_Learning_guide.md]] 3.3. It decides the number and timing of activities, which [[Active_Learning_guide.md]] 2.1 leaves to the session plan, and writes no course calendar, lecture notes, slides, or handouts. A session plan:

- links what students should learn, what they and the instructor do, and how the instructor checks understanding, each shaping the next;
- places questions and their answers, written in advance, since questions made up on the spot tend to be low level;
- spreads practice and checks at a pace that holds attention;
- shows what to cut or add, so that the instructor can adjust during the session.

### 2.2 The session plan and its quality elements

Section 4 returns one output, the session plan, with three elements:

1. **Header.** The topic, the session length, the LOs served, and two or three session objectives, ranked.
2. **Table of blocks.** One row per block, in order, grouped under Introduction, Session content, and Wrap-up. Name each block by what happens in it; a block that carries an approved output takes the output's name. After the name come Time, Mode, Instructor does, and Students do.
3. **Closing line.** What to cut if time runs short, and what to add if time is left.

- Header template: `Topic: [topic]. Session length: [n] minutes. LOs served: LO [n]. Session objectives (ranked): (1) [objective] Serves: LO [n]. (2) [objective] Serves: LO [n].`
- Table template:

| Block | Time | Mode | Instructor does | Students do |
|---|---|---|---|---|
| **Introduction** | | | | |
| [name] | [total] ([parts]) | [mode] | [instructor's part] | [students' part] |
| **Session content** | | | | |
| **Wrap-up** | | | | |

- Closing line template: `If time runs short, cut: [what, in order]. If time is left, add: [an approved output not yet placed, a further example, or a question to the class].`
- A session plan adds to the approved outputs and never changes, repeats, or contradicts them; a block that carries one names it and does not restate it. Every task that students do on course content comes from an approved output. Apart from the first-session additions (3.2), the plan writes only what the instructor does around them.

### 2.3 Parts of a session plan

| Part | What it is | How to write it |
|---|---|---|
| Topic | The subject of the session. | As the inputs name it. |
| Session length | Minutes from start to end. | From the inputs; all block times add up to it. |
| LOs served | The approved LOs the session teaches or practices. | By number, from the inputs; add none. |
| Session objectives (ranked) | What students should be able to do by the end of the session. | Two or three, by the rules of [[Learning_Objectives_guide.md]] 2.2: "Students will be able to" plus one observable action verb and an object that a simple check can test. End each with "Serves: LO [n]"; ask for no more than that LO states; never add one to the list of LOs. Rank them (3.3). |
| Introduction | The blocks before the new material. | Opening messages, then an opening for interest or prior knowledge (3.1). |
| Session content | The main part. | Lecture blocks and blocks that carry approved outputs, ordered by 3.3. |
| Wrap-up | The last part. | Summary, remaining questions, assignments and preview (3.1). |
| Time | The block's length in minutes, never a clock time. | Total, then parts. For an approved output in which students produce answers: `[total] ([work] work + [answers] answers + [spare] spare)`, with the work copied from the output. Otherwise: `[total] ([estimate] + [spare] spare)`. Label "estimated" any time that an approved output does not state. Half minutes are allowed. |
| Mode | How the class works in the block. | Lecture, whole-class discussion, alone, pairs, small groups, or larger groups; join stages with "then" ("alone, then pairs"). For an approved output, its own grouping, such as teams. |
| Instructor does | The instructor's part. | Lecture block: key points, the example or application, any visual, and each question to the class with its expected answer, in short phrases, not lecture notes. Approved output: its name and the instructor's cue before or after it. |
| Students do | The students' part. | Lecture block: listen and take notes; one or a few answer each question. Approved output: its name and what students produce, such as a vote or a sentence; the output holds the rest. |
| Closing line | Two parts below the table. | "If time runs short, cut:" in the order 3.3 gives. "If time is left, add:" an approved output not yet placed, a further example, or a question to the class, never a new activity. |

A question to the class belongs to its lecture block, written with its expected answer: one or a few students answer aloud, with no time set aside for everyone, so it is not an activity and gets no activity plan. Once every student or group gets time to produce an answer, the task is an activity ([[Active_Learning_guide.md]] 2.3: an activity requires an answer from every student or group) and needs an approved activity plan. Write each question in advance, with a second wording in case the first draws no response. "Do you have any questions?" and "Is that clear?" usually meet silence, which shows nothing about understanding. Types of question:

- **Kinds of task, named as in [[Active_Learning_guide.md]] 2.3:** start a solution or take the next step, predict, brainstorm, and think of a question.
- **Define in one's own words:** in terms a student just starting the course could follow; ask only for a definition the instructor can give clearly.
- **Explain a familiar phenomenon** with course concepts, such as why a wind feels colder than still air at the same temperature.
- **Think about what was just calculated:** why a result makes sense, what is wrong with an implausible one, or how to verify it; this overlaps "explain a discrepancy" ([[Active_Learning_guide.md]] 2.3).

### 2.4 Weak versus strong session plans

Each row shows part of a plan, named by its first word.

| Weak plan | Why it fails | Strong plan |
|---|---|---|
| Header: "Topic: heat exchangers. Session length: 50 minutes. LOs served: LOs 3-6. Session objectives: define the overall heat-transfer coefficient; derive the log-mean temperature difference; size a counterflow exchanger; compare it with parallel flow; apply the effectiveness method; discuss fouling." (heat transfer) | Not aligned or feasible: six unranked objectives across four LOs leave no time for practice, and nothing shows what to cut. | Header: "Topic: counterflow heat exchangers. Session length: 50 minutes. LOs served: LO 4. Session objectives (ranked): (1) Students will be able to write the log-mean temperature difference for a counterflow exchanger from its four end temperatures. Serves: LO 4. (2) Students will be able to size the exchanger's area from the energy balance and that difference. Serves: LO 4." |
| Block: "Lecture: read out the names and formulas of twelve functional groups. Time: 20. Students do: copy them." (organic chemistry) | Not aligned: most of the session goes to content students can only memorize, while LO 2 asks them to explain acidity. | Block: "Lecture: how a group's structure sets its acidity. Question: 'Which is more acidic, ethanol or acetic acid, and why?' Expected answer: acetic acid, because the charge left when its proton leaves is shared by two oxygens. Time: 7 (6 + 1 spare)." The twelve groups go in a handout. |
| Blocks: "Lecture: derive the Fourier series and its coefficients. Time: 15. Lecture: one textbook example. Time: 5." (signals and systems) | Not meaningful: theory comes first, so students cannot tie the method to anything they know. | Blocks: "Opening: play a guitar note and show its spectrum; ask, 'Why are the peaks evenly spaced?'; the lecture answers it. Time: 3 (2.5 + 0.5 spare). Lecture: the Fourier series, introduced to explain those peaks, then a square wave. Time: 7 (6 + 1 spare)." |
| Block: "Lecture: work a full nodal analysis of a circuit with a dependent source, then ask, 'Any questions?' Time: 18." (circuits) | Not paced: an 18-minute stretch with no reason given and no stop at the hard step, closed by a question that meets silence. | Blocks: "Lecture: choose the reference node; write the routine node equations. Time: 5 (4 + 1 spare). Activity plan 'Dependent node'. Time: 5 (2 work + 2 answers + 1 spare). Lecture: solve the equations. Question: 'How can we check this result?' Expected answer: the powers of all elements sum to zero. Time: 5 (4 + 1 spare)." |

## 3. Lesson Planning Application Guide

Build each block from 3.1, add 3.2 for a first session, and apply the rules in 3.3.

### 3.1 Kinds of block

The stated length is the one given where the kind of block is described; "not stated" means that none is given, so set it with 3.3.

| Kind of block | What it is and how to plan it | Stated length | Engineering sample | Other-field sample |
|---|---|---|---|---|
| Opening messages | The session objectives ("Today's session will prepare you to ..."), the plan for the session, and anything else to say up front. State how students should take part and why it serves them; give the first-use note when 3.3 calls for it. | Not stated. | "Today: write the log-mean temperature difference and size an exchanger with it. Agenda: example, derivation, two short tasks, summary." | Economics: "Today: show a price ceiling on a diagram and explain its shortage. Anyone may be called on; answering aloud is practice for the midterm." |
| Opening for interest or prior knowledge | Connect the material to students before teaching it: an application, a familiar phenomenon, a short video, a historical event, a story, a dilemma, or a problem they can solve by the end. Students take part only through a question to the class, such as a show of hands, or an approved output, such as a prior-knowledge Check. | Not stated. | Show a bridge deck twisting in wind; ask, "What would an engineer need to know to predict this?" | Economics: show a waiting list for rent-capped apartments; ask, "Why would a cap leave people waiting?" |
| Lecture block | One small portion of new material: key points, an example or application from a context students know, any visual, and questions to the class with expected answers (2.3). Show a method on widely different problems and state when it applies. End with an approved output or a question to the class. | Roughly six minutes, about the span of most students' attention. | Key point: moment from shear. Visual: a beam's shear diagram. Question: "Where is the moment largest?" Expected answer: where the shear crosses zero. | Statistics: key point: what a p-value means. Visual: a null distribution, one tail shaded. Question: "Is p = 0.03 a 3% chance that the null hypothesis is true?" Expected answer: no; it is the chance of data this extreme or more if it is true. |
| Change of pace | A short shift within lecture, with no approved output: discuss a video, photos, or a screencast; run a physical or simulated demonstration, ideally one that tests a prediction just made; tell a course-related story from experience; answer students' questions; or have a practicing professional describe the work. It does not end a stretch of lecture (3.3). | Not stated. | Swing two pendulums of different mass to test the class's prediction about their periods. | Biology: show a time-lapse video of a dividing cell, naming each stage. |
| Approved activity plan | One activity plan, placed as approved right after the material it practices, with the time for answers and spare time added; everything else stays as written. | Set by the plan, plus answers and spare time. | "Exchanger sizing, step 2" after the energy balance. Time: 5 (2 work + 2 answers + 1 spare). | Economics: "Price ceiling" after equilibrium. Time: 4 (1.5 work + 2 answers + 0.5 spare). |
| Other approved output | An assessment-plan entry that takes place in a session, a prior-knowledge Check or Remedy, or the in-session part of a feedback line, placed as approved (3.3). | Set by the output; if not, estimated. | Quiz 4 at the start of the session, as its entry's Timing states. | History: the Minute Paper entry (most important point learned; question still open) at the end of Friday's session. |
| Reading from a handout with gaps | Students read the straightforward parts; each gap is filled by lecture or an approved activity plan, or left for outside the session (below). | Brief: stop when most students have read the part. | Students read the setup of laminar pipe flow; an approved activity plan fills the gap for the mass flow rate. | Statistics: students read the definitions of mean and standard deviation; a lecture fills the gap for the standard error. |
| Summary | The main points, restated by the instructor ("Today we ...") with one or two students asked to add, or written by every student through an approved output such as the Minute Paper; read those before the next session and open it by clearing up what they show. | A few minutes at the end, with remaining questions. | "Today we wrote the log-mean temperature difference and sized an exchanger"; one student adds the step that most often goes wrong. | Psychology: the Minute Paper entry; the next session opens with the most common open question. |
| Remaining questions | Time for students' questions. Plan for the likely ones, and decide which help and which would sidetrack the session. | A few minutes at the end, with the summary. | Answer "Why not the arithmetic mean?"; take "How are exchangers cleaned?" after the session. | History: answer "Can a biased source be evidence?"; take "Which edition should I buy?" afterward. |
| Assignments and preview | Work due before the next session, and how the next topic connects to this one, which can spark interest. Without the next topic, omit the preview and report it. | Not stated. | "Problem set 6 is due next week. Next: counterflow or parallel flow, with today's exchanger." | Economics: "Problem set 3. Next: the shortage when the ceiling is lifted." |

Handouts with gaps:

- **What goes where:** The handout holds the straightforward parts: definitions, facts, simple math, diagrams, and plots. Gaps go at the most important or difficult parts: answers to questions, missing steps of solutions and derivations, and visuals to draw, such as free-body and circuit diagrams, molecular structures, and flow charts. Blanking those parts out of existing notes makes the handout.
- **Time saved:** Students read faster than the instructor can speak and write, so session time goes to the gaps.
- **Three ways to fill a gap:** (1) lecture on it while students copy it in; (2) have students fill it through an approved activity plan, then write the correct response on the board; (3) leave it for students to complete outside the session, finding out before the next test what goes there. When behind schedule, use the third way more for easier or less important material.
- **What is known:** In several studies, students given incomplete notes earned higher exam grades, course grades, and marks on conceptual questions than students given complete notes; students busy copying cannot attend fully to explanations. Some complain about gaps at first; complaints usually stop once most see the benefit. Chunked problem analysis, in which students work the hard parts of a solution as activities, uses the same kind of handout ([[Active_Learning_guide.md]] 3.1).

### 3.2 Additions for the first session

Add these only when the user says the session is the first of the course. That session should convey the instructor's interest in the field, spark students' interest, show students they are welcome, and set expectations. Put them in the Introduction, each named "First-session addition": it practices no LO, so it is not an activity plan, and the session plan writes it. The earlier guides already schedule the week 1 Checks, such as a short, low-stakes quiz on prerequisites ([[Prior_Knowledge_guide.md]] 3.3; [[Assessments_guide.md]] 3.3), and the first-use note ([[Active_Learning_guide.md]] 2.2); place them as 3.3 says.

| Addition | What it is | What it includes |
|---|---|---|
| Course information | The basic facts of the course. | Goals (the approved LOs), content and readings, kinds of assessment and grading policies, important dates, and how to reach the instructors. |
| About the instructor | What the instructor shares. | What to call them, why the field and the course fascinate them, and their teaching approach. |
| About the students | Students describe themselves on an index card or an online survey, or by interviewing a classmate. | Preferred name and its pronunciation; year and intended major; prior coursework on the subject; why they take the course; what they hope to learn; their questions. Prior coursework here is self-report, not a prior-knowledge Check. |
| Barriers to taking part | A short talk about taking part. | Ask about students' experiences of taking part in other courses; acknowledge that it is hard for some and gets easier with practice. |
| Expectations and why they matter | How students are expected to take part in sessions, and how that serves them. | The expectations, as the syllabus states them, and their benefit: taking part helps students learn and builds career skills. Fuller option: students reflect on how the expectations fit their academic and career goals. |
| Community-building | An early chance to connect with the class. | A low-stakes community-building task, such as an icebreaker. Fuller option: students and instructor write community agreements on how they will interact and engage. |

### 3.3 Selecting, ordering, and timing blocks

- **Session objectives:** Write two or three; a longer list does not fit one session. Take each from an LO the session serves, at or below its tagged level and never broader. Rank them by asking which could not be omitted if time ran out and which could be skipped. If a topic's value to students' interests and goals cannot be shown, question whether the session needs it.
- **Order:** Put applications before theory. Open a topic with a question or problem that students would usually meet only after the basic material; give them a short time, through a question to the class or an approved activity plan, to consider how they would approach it (what they know, what they must find out, where to start); then teach the material that answers it. When the content can no longer be taught through that problem, bring up a new one. Brief struggle of this kind deepens learning and helps later recall. A case can also come before the material it needs (case studies: a real-life story with a prompt that makes students combine course knowledge with the situation; see [[Active_Learning_guide.md]] 3.1). In a procedure, go quickly through routine steps or put them in a handout, and give each hard step to an approved activity plan where one exists. Move material that students only memorize to a handout, keeping session time for higher-level work.
- **Pacing:** Most students' attention to a lecture begins to drift after about six minutes, first briefly and then for longer, so lecture in brief intervals of roughly that length; to vary the frequency of activities, let the time between two range from one minute to twenty. Attention in a lecture peaks about ten minutes in ([[Active_Learning_guide.md]] 1.2); two other accounts give, respectively, a gap between activities of 1 to 15 minutes, with a warning that more than about 15 minutes of lecture may lose over half the class, and an aim of at least one activity about every 20 minutes ([[Active_Learning_guide.md]] Step 5).
- **Pass line:** An approved output in which students produce an answer comes at least every 15 minutes. A stretch of lecture over 15 and up to 20 minutes passes if the plan gives the reason in the Instructor does cell of its first block. A longer stretch passes only if the user accepts it: mark it in that cell, with its length, and report it in the return. A reason or a mark is allowed only when no approved output can break the stretch; otherwise place the output. A stretch runs from the end of one such output, or the start of the session, to the start of the next, or the end of the session. Questions to the class and changes of pace do not end it; a first-session addition in which students produce an answer does.
- **Recurring entries:** When an assessment-plan entry recurs, such as two concept tests a week, place each instance that falls in this session, name what it checks, and list its question as still to write. Say which instances this session holds, so that no other session repeats them.
- **Setting times:** Estimate each block and add spare time, more where the length depends on students (activities, answers, discussion) than where the instructor controls it. For each approved output in which students produce answers, estimate and count the time to collect and discuss them, which activity plans do not state. Keep a few minutes at the end for the summary and remaining questions.
- **When time runs short:** Cut first what serves the lowest-ranked objective, and what the instructor says before what students do. Leave easier or less important gaps for students to fill outside the session. Cut an approved output last, moving it to the next session and saying so in the return. During the session, adjust to students' needs by the ranked objectives.
- **When time is left:** Add an approved output not yet placed, a further example, or a question to the class, never a new activity.
- **Class size and the room:** A class is large when the instructor cannot read every response before the next session ([[Prior_Knowledge_guide.md]] 3.3). Keep each approved output's grouping and way of collecting answers. Have students work at the board only in a small class. When the room is not supplied, plan no block in which students move or regroup; if an approved activity plan needs that, state what it needs and ask the user to confirm ([[Active_Learning_guide.md]] 3.3).
- **Placing approved outputs:** Place an activity plan for an LO the session serves right after the material it practices; one marked as a long activity needs the time and the room it states. Place an assessment-plan entry that takes place in a session when its Timing falls in this one, judged by the session's week when supplied. Place week 1 Checks in the first sessions, other Checks before the material they check, and each Remedy right after its Check, marked "only if" the Check shows the problem, with its time counted. Place the in-session part of a feedback line with its entry. Use a rubric criterion's top level as the expected answer to a question to the class, and a lower level or a sample comment as the likely wrong answer. Place nothing that an approved session plan for the same course already holds, unless its entry recurs.
- **First-use note:** In the opening messages of the first session with activities, tell students what they will be asked to do and why it serves them, and in the first few group activities direct students who start alone to work with a neighbor ([[Active_Learning_guide.md]] 2.2). If earlier sessions are unknown, include the note, marked "skip if already given".
- **First session:** When the user says it is the first session of the course, add the rows of 3.2.
- **Sharing the plan:** Show students a brief agenda and the session objectives on the board, a slide, or a handout, and keep the agenda in view; it helps them follow, remember, and see the reason for each block.
- **After the session:** Note what worked and why, what to change, which blocks ran long or short, and any objective not reached; student feedback, peer observation, or a video of the session adds more.
- **Laboratory session:** Only when the user says the session is a laboratory session, give the goal of the experiment and only the instruction needed to keep students and equipment safe, and leave design, running, and analysis to students.

## 4. Integrated Design Protocol for AI Agents

### Step 1. Confirm the inputs

Six inputs must already exist before this guide is read: the course context from [[Learning_Objectives_guide.md]] Step 1 (**topic, audience, class size, prerequisites, duration**), the approved LOs with their tags in `[course_topic]/Learning_Objectives.md`, the approved assessment plan in `[course_topic]/Assessments.md`, the approved activity plans in `[course_topic]/Active_Learning.md`, the **session length**, and the **session to plan**: its topic and the LOs it serves.

1. If any is missing or unclear, stop and ask the user. Do not infer it. If the calling instructions do not name the session, ask: "This guide plans one session at a time. Which session (you may call it a lecture) should I plan first? Give its topic and the LOs it serves."
2. Use if supplied, and never stop for them: the confirmed prior-knowledge items in `[course_topic]/Prior_Knowledge.md`; the rubrics, sample comments, and feedback lines in `[course_topic]/Rubrics_n_Feedback.md`; whether students can move and regroup in the room; whether this is the first session; session plans already approved for the same course in `[course_topic]/Lesson_Planning.md`; the session's week; the next session's topic.
3. Assume a lecture unless the user says recitation or flipped class (2.1), or laboratory session (3.3).
4. Optional, for a redesign: run an existing session plan through Step 5 and keep what passes.

### Step 2. Set the session objectives (Sections 1, 2.3, 3.3)

1. From the LOs served, write two or three session objectives (2.3), each ending "Serves: LO [n]".
2. Rank them.
3. Keep only the content they need; move material that students only memorize to a handout.

### Step 3. Gather the approved outputs (Section 3.3)

1. List every approved output that belongs in this session: activity plans for the LOs served; assessment-plan entries that take place in a session and fall in this one; prior-knowledge Checks and Remedies for its material; the in-session parts of those entries' feedback lines; rubric criteria for those LOs. Skip outputs that approved session plans already hold, unless their entry recurs.
2. Note each output's grouping and time; mark any time to estimate.
3. Name each instance of a recurring entry, its question still to write.

### Step 4. Arrange and time the blocks (Sections 2.3, 3.1, 3.2, 3.3)

1. Introduction: opening messages, then an opening for interest or prior knowledge.
2. Session content: applications before theory; small lecture portions, each ending with an approved output or a question to the class; each approved output placed by 3.3.
3. Wrap-up: summary, remaining questions, assignments and preview.
4. For a first session, add the rows of 3.2.
5. Fill in Time, Mode, Instructor does, and Students do (2.3); make the times add up to the session length.
6. Apply the pass line (3.3): write the reason for a stretch over 15 and up to 20 minutes, or mark a longer one, in the Instructor does cell of its first block.
7. Write the closing line.

### Step 5. Validate against the quality checklist

Test the plan. Rewrite and retest any failure.

| Test | Pass condition |
|---|---|
| Aligned | Every session objective names an approved LO that the session serves and asks for no more than that LO states. Every session objective is taught in a block and checked at least once, by an approved output or a question to the class. Every block serves a session objective. Session time goes to what the objectives need, at the level the LOs are tagged. |
| Meaningful | The Introduction connects the new material to what students already know or care about. Every important concept or method comes with an example or an application, placed before the theory where the content allows. Supplied prior-knowledge items are used. |
| Paced | The plan meets the pass line (3.3). A block that shows a procedure stops at each hard step for an approved activity plan or, where none exists, a question to the class. The gaps between approved outputs and the kinds of block vary. |
| Feasible | The block times, with the time for answers, add up to the session length, with spare time and a few minutes at the end. Both parts of the closing line are filled in. Every block fits the class size and, when supplied, the room. |

Then check the whole plan: the header and all three parts are present; every approved output that belongs in this session is placed as approved, and none is changed, repeated, or contradicted; no block holds an activity that is not an approved output, apart from the first-session additions in 3.2; the first-use note is handled as 3.3 says; the additions in 3.2 are present when this is the first session; every marked stretch is reported in the return as `Marked stretch: [n] minutes of lecture, [block] to [block]. No approved output fits. A further activity plan here would practice LO [n]. Design one with Active_Learning_guide.md, or accept the stretch.` Return the plan to the user for approval, with every marked stretch, every question still to write, and every handout or visual still to prepare.

### Worked example A: Introductory biology

- **Step 1.** Inputs from worked example A of the five earlier guides (cell biology; class size 200; 10 weeks): LOs 1-4, entries 1-5, activity plans "Membrane folds" and "Graph setup", prior-knowledge items 1-2, and feedback lines 1-5; no rubric. Supplied: 50 minutes; students cannot move and regroup; not the first session; week 2; the next session starts the enzyme unit. No session is named, so Step 1 asks which to plan first, saying that the guide plans one session at a time; the user names the mitochondrion session, serving LO 2.
- **Step 2.** Two objectives from LO 2 (`Understand / Conceptual`); identifying the parts ranks second because it only supports the explanation.
- **Step 3.** Belong: "Membrane folds"; entry 2's concept tests, the first of which is the Check of prior-knowledge item 2, with feedback line 2; that item's Remedy; and entry 3's weekly problem set, the assignment. Entry 2 recurs, so each concept test is placed by name, its question still to write. "Graph setup" practices LO 3.
- **Step 4.** Topic: the mitochondrion. Session length: 50 minutes. LOs served: LO 2. Session objectives (ranked): (1) Students will be able to explain how the folds of the inner membrane let a mitochondrion produce more energy. Serves: LO 2. (2) Students will be able to identify the outer membrane, the inner membrane with its folds, and the matrix on a diagram of a mitochondrion. Serves: LO 2.

| Block | Time | Mode | Instructor does | Students do |
|---|---|---|---|---|
| **Introduction** | | | | |
| Opening messages | 2 (1.5 + 0.5 spare) | Lecture | Objectives and agenda on a slide. First-use note; skip if already given. | Listen. |
| Opening: heart muscle | 2 (1.5 + 0.5 spare) | Lecture | Micrograph of a heart-muscle mitochondrion packed with folds. Ask: "Heart muscle never rests. Why might its mitochondria have so many folds?" Take two guesses; "Membrane folds" gives the expected answer. | Listen; two guess. |
| Concept test 1 (Check) | 7 (3 estimated work + 3 answers + 1 spare) | Alone, then pairs if the vote splits | Run the first concept test of entry 2, the Check of prior-knowledge item 2, before any teaching on the mitochondrion; then feedback line 2. Question still to write. | A vote, a second vote if split, one sentence. |
| Remedy, item 2 | 2 (1.5 estimated + 0.5 spare) | Lecture | Only if many answers place respiration in the lungs: the Remedy of prior-knowledge item 2. | Listen. |
| **Session content** | | | | |
| Lecture: parts | 6 (5 + 1 spare) | Lecture | Key points: outer membrane; folded inner membrane; matrix. Example: the opening micrograph, now labeled. Visual: labeled diagram beside it. Question: "Is the matrix inside or outside the inner membrane?" Expected answer: inside. | Listen and take notes; one answers. |
| Lecture: energy release | 7 (6 + 1 spare) | Lecture | Key points: cells release energy from food in steps; the last steps run on proteins in the inner membrane. Example: the heart cell's constant demand. Visual: the inner membrane with its proteins. Question: "If a poison blocked those proteins, where would most energy release stop?" Expected answer: in the mitochondria, on their inner membranes. | Listen and take notes; one answers. |
| Membrane folds | 6 (2 work + 3 answers + 1 spare) | Alone, then pairs | Run activity plan "Membrane folds"; then return to the opening question. | Two sentences, then a pair's agreed answer. |
| Lecture: folds and demand | 6 (5 + 1 spare) | Lecture | Key point: cells that use more energy have more mitochondria, with more folds. Example and visual: heart muscle crowded with mitochondria. Question: "If a disease flattened the folds, which organs would show it first?" Expected answer: those using the most energy, such as heart, brain, and muscle. | Listen and take notes; one answers. |
| Concept test 2 | 7 (3 estimated work + 3 answers + 1 spare) | Alone, then pairs if the vote splits | Run the week's second concept test of entry 2, on how the folds affect energy production; then feedback line 2. Question still to write. | A vote, a second vote if split, one sentence. |
| **Wrap-up** | | | | |
| Summary | 2 (1.5 + 0.5 spare) | Lecture | "The inner membrane holds the proteins that release energy; its folds make room for more of them." | Listen. |
| Remaining questions | 2 (1.5 + 0.5 spare) | Whole-class discussion | Likely: "Do plant cells have mitochondria?" (yes). | Ask questions. |
| Assignments and preview | 1 (0.5 + 0.5 spare) | Lecture | The week's problem set (entry 3). Preview: the enzyme unit; many inner-membrane proteins are enzymes. | Listen. |

- Closing line: "If time runs short, cut: the micrograph in 'Lecture: parts' (objective 2 ranks lower), then 'Lecture: folds and demand' down to its question; last, move concept test 2 to another week-2 session and say so in the return. If time is left, add the question 'Mature red blood cells have no mitochondria; where do they release energy from food?' Expected answer: in the cytoplasm, and far less of it."
- **Step 5.** The first draft ran the opening question and three lecture blocks between the Check and "Membrane folds", a 23-minute stretch with the week's second concept test unplaced, so it failed Paced. Moving the opening question ahead of the Check, placing "Membrane folds" right after "Lecture: energy release", and adding concept test 2 leaves no stretch over 15 minutes. Objective 1 is checked by "Membrane folds" and concept test 2, objective 2 by the question in "Lecture: parts"; all 200 students stay seated. The other tests and the whole-plan check pass; prior-knowledge item 1 supports LO 3, which this session does not serve. The return lists both concept-test questions as still to write, says that this session holds both of week 2's concept tests, and notes the first-use note marked "skip if already given".

### Worked example B: Senior capstone design

- **Step 1.** Inputs from worked example B of the five earlier guides (engineering capstone design; class size 40; two 10-week terms): LOs 1-5, entries 1-6, activity plans "Client review" and "Gap analysis", prior-knowledge items 1-2, the rubric, sample comments 1-3, and feedback lines 1-6. The calling instructions name the session (concept selection, serving LO 2) and supply: 80 minutes; students can move and regroup; not the first session; term 1, week 5; next, teams start the concept-selection report. These settle what "Client review" asked the user to confirm: time for a long activity, and a room where partners can face each other.
- **Step 2.** Three objectives from LO 2 (`Evaluate / Conceptual`) and the rubric criterion Concept selection; pros and cons rank first, because both approved outputs for LO 2 in this session work on them.
- **Step 3.** Belong: "Client review"; entry 3, the concept grid, timed for week 5, with feedback line 3; the rubric criterion Concept selection; the Remedy of prior-knowledge item 1, which applies at each design task; and entry 6's milestone 2, the next assignment. "Gap analysis" practices LO 4; entries 1, 2, 4, and 5 fall in other weeks.
- **Step 4.** Topic: concept selection. Session length: 80 minutes. LOs served: LO 2. Session objectives (ranked): (1) Students will be able to judge a design concept against the requirements, tying each pro and con to a requirement's target value. Serves: LO 2. (2) Students will be able to base each weight in a decision matrix on a client priority and each score on an estimate, calculation, or test. Serves: LO 2. (3) Students will be able to justify a selected concept by naming its weakest point against the requirements and how the design answers it. Serves: LO 2.

| Block | Time | Mode | Instructor does | Students do |
|---|---|---|---|---|
| **Introduction** | | | | |
| Opening messages | 3 (2 + 1 spare) | Lecture | Objectives and agenda; today's grid feeds milestone 2. First-use note; skip if already given. | Listen. |
| Opening: rejected prototype | 4 (3 + 1 spare) | Lecture | Story from practice: a team picks the concept its members like best, and the client rejects the prototype. Ask: "What should the team have judged the concepts against?" Expected answer: the client's requirements. | Listen; one or two answer. |
| **Session content** | | | | |
| Lecture: pros and cons | 7 (6 + 1 spare) | Lecture | Key point: a pro or con counts only when it names a requirement and how the concept meets or misses its target. Example and visual: a sample concept, each pro and con linked to a requirement. Question: "'Concept B looks sleek.' Is that a pro?" Expected answer: only if a requirement covers appearance; likely wrong answer (level 1 of Concept selection): yes. | Listen and take notes; one answers. |
| Client review | 16 (10 work + 5 answers + 1 spare) | Pairs | Run activity plan "Client review", a long activity; partners turn to face each other. | Pros and cons; the client's rejections and why. |
| Concept grid | 18 (12 estimated work + 5 answers + 1 spare) | Teams, then whole-class discussion | Run entry 3 on each team's three concepts, with the Remedy of prior-knowledge item 1 only if the week 1 diagnostic showed core analysis inactive; then the discussion of feedback line 3. | One grid per team; points for the discussion. |
| Lecture: weights | 8 (7 + 1 spare) | Lecture | Marked stretch: 21 minutes, to the end of "Lecture: totals and justification"; no approved output fits. Key point: each weight rests on a client priority. Example: a client who ranks cost above mass. Visual: a decision matrix, requirements as rows, with weights. Hard step, as a question: "What must be true of the weights for cost and mass?" Expected answer: cost gets the larger weight, with the client's ranking as its basis. | Listen and take notes; one answers. |
| Lecture: scores | 8 (7 + 1 spare) | Lecture | Key point: each score rests on an estimate, calculation, or test; weighted totals follow. Example: concept A's mass from a hand calculation, B's from a guess. Visual: the matrix with scores. Hard step, as a question: "Which mass score can the report defend?" Expected answer: A's, because it rests on a calculation (level 3 of Concept selection). | Listen and take notes; one answers. |
| Lecture: totals and justification | 5 (4 + 1 spare) | Lecture | Key point: the justification names the chosen concept's weakest point and how the design answers it. Example and visual: totals for a winner that scores lowest on cost, that score circled. Question: "What must the justification say?" Expected answer: that cost is its weakest point, and how the design keeps cost within its target. | Listen and take notes; one answers. |
| Self-assessment | 3 (2 estimated work + 1 spare) | Teams | Ask teams to mark, as feedback line 3 says, the level of Concept selection their grid would reach. | One rubric level per team. |
| **Wrap-up** | | | | |
| Summary | 3 (2 + 1 spare) | Lecture | The three steps: pros and cons tied to requirements; weights and scores with a stated basis; a justification naming the weakest point. Ask one student what to tell a teammate who missed the session. | Listen; one adds. |
| Remaining questions | 3 (2 + 1 spare) | Whole-class discussion | Likely: "May two requirements share a weight?" (yes, if the client ranks them equally). | Ask questions. |
| Assignments and preview | 2 (1.5 + 0.5 spare) | Lecture | Teams repair weak criteria in their grids, as entry 3's Use states. Preview: the concept-selection report, milestone 2 of entry 6, scored on Concept selection. | Listen. |

- Closing line: "If time runs short, cut: 'Lecture: totals and justification' down to its question (objective 3 ranks lowest), then the visual in 'Lecture: weights'; last, move the self-assessment to the next session and say so in the return. If time is left, add a further example in which a small change to one weight changes the selected concept."
- **Step 5.** "Client review" and the grid practice the first step, and the self-assessment needs the whole rubric criterion, so no approved output can break the 21 minutes from "Lecture: weights" to the end of "Lecture: totals and justification". The plan marks the stretch; Paced passes only if the user accepts it, and the return reports it: Marked stretch: 21 minutes of lecture, "Lecture: weights" to "Lecture: totals and justification". No approved output fits. A further activity plan here would practice LO 2. Design one with [[Active_Learning_guide.md]], or accept the stretch. With no activity plan for weights or scores, each hard step stops for a question to the class. Objective 1 is checked by "Client review" and the grid, objective 2 by the questions on weights and scores, objective 3 by the question on justification and the self-assessment. The other tests and the whole-plan check pass. The return also notes the first-use note marked "skip if already given".

## Appendix: Quick-Reference Cheat Sheet

**1. Inputs**

- ☐ Course context, approved LOs with tags, assessment plan, activity plans, session length, and the session to plan present; otherwise stop and ask.
- ☐ No session named: asked which to plan first, saying the guide plans one session at a time.
- ☐ Supplied items used and never stopped for: prior-knowledge items, rubrics, sample comments, feedback lines, room, first session, approved session plans, week, next topic.
- ☐ Lecture assumed unless recitation, flipped class, or laboratory session.

**2. Session objectives**

- ☐ Two or three, "Students will be able to" plus an observable verb, ending "Serves: LO [n]", no broader than the LO.
- ☐ Ranked; only the content they need.

**3. Approved outputs**

- ☐ Every approved output that belongs listed; none already held by an approved session plan unless its entry recurs.
- ☐ Groupings and times noted; missing times marked to estimate.
- ☐ Recurring entries placed by instance, questions listed as still to write.

**4. Blocks and times**

- ☐ Introduction: opening messages, then an opening for interest or prior knowledge.
- ☐ Applications before theory; small portions, each ending with an approved output or a question to the class.
- ☐ Lecture blocks: key points, example or application, any visual, questions with expected answers.
- ☐ Approved outputs placed as approved, named, not restated; hard steps to approved activity plans; memorize-only material in a handout.
- ☐ Wrap-up: summary, remaining questions, assignments and preview.
- ☐ Time, Mode, Instructor does, and Students do for every block; answers and spare time counted; total equals the session length.
- ☐ Stretches over 15 minutes given a reason, over 20 marked; both only when no approved output fits.
- ☐ Closing line: what to cut and what to add, never a new activity.
- ☐ First session: rows of 3.2, each a "First-session addition".

**5. Validate**

- ☐ Aligned: objectives tied to LOs, no broader; each taught and checked; every block serves one; time at the tagged level.
- ☐ Meaningful: Introduction connects; examples or applications before theory; supplied prior-knowledge items used.
- ☐ Paced: pass line met; hard steps stop for an activity plan or a question; gaps and kinds of block vary.
- ☐ Feasible: times add up with spare time and a few minutes at the end; closing line complete; fits class size and room.
- ☐ Whole-plan check: header and three parts; approved outputs placed as approved; no unapproved activity; first-use note handled; first-session additions when needed; marked stretches reported.
- ☐ Plan returned for approval, with marked stretches, questions still to write, and handouts or visuals to prepare.

## References

1. Felder, R. M., & Brent, R. (2016). *Teaching and learning STEM: A practical guide*. John Wiley & Sons. Chapter 4, "Planning Class Sessions" (pp. 67-87).
2. Milkova, S. (n.d.). *Strategies for effective lesson planning*. Center for Research on Learning and Teaching (CRLT), University of Michigan. https://crlt.umich.edu/gsis/p2_5 (accessed December 21, 2026).
3. University of Washington, Teaching@UW. (n.d.). *Teaching the first day of class*. https://teaching.washington.edu/engaging-students/teaching-the-first-day-of-class/ (accessed December 21, 2026). Used: the aims of a first day and its three suggestions.
4. University of Washington, Teaching@UW. (n.d.). *Promoting attendance and participation*. https://teaching.washington.edu/engaging-students/participation/ (accessed December 21, 2026). Used: three strategies: acknowledge the barriers to engagement, set expectations and explain why they matter, and be intentional about community-building.
5. Course slides, "Lesson Planning," Week 7, February 18, 2026 (unpublished).

**Source map**

- Section 1: reference 1 (Table 4.1-1 and sections 4.2-4.6) and reference 2 (steps 1, 5, and 6, and presenting the plan). 1.1 follows reference 1 (Table 4.1-1, error 1) and reference 2 (steps 1 and 6). 1.2 follows reference 1 (sections 4.3 and 4.3.1); its scenario adapts the angular-motion example there. 1.3 follows reference 1 (section 4.3), with a clause and a pointer to [[Active_Learning_guide.md]] 1.2. 1.4 follows reference 1 (section 4.4). 1.5 follows reference 1 (section 4.6), with a pointer to [[Assessments_guide.md]] 3.1 for concept maps. 1.6 follows reference 1 (section 4.2) and reference 2 (steps 5 and 6, and presenting the plan). All other scenarios are original illustrations.
- Section 2: in 2.1, "session plan" and "session objective" translate the terms of references 1 and 2. A session objective is stated, as reference 2 states it, as what students can do by the end of the session; reference 1 says after the session and study of its material. "Block" and "approved outputs" are this guide's terms, and the scope is a convention of this guide. The purposes follow reference 2 (the three things a plan integrates, and its figure) and reference 1 (section 4.2, on questions written in advance). In 2.2, the header follows reference 1 (section 4.2) and reference 2 (step 1); the three parts take their names from reference 2 (step 2, the introduction) and reference 1 (section 4.2, the outline of session content and the wrap-up); Time and the closing line follow reference 2 (step 6). The columns Mode, Instructor does, and Students do are course practice (reference 5), with partial support from reference 2 (step 3: what the instructor will do to explain the topic, and what students will need to do) and reference 1 (section 4.4: vary what students do and what the instructor does). Two choices differ from reference 1 (section 4.2): the plan is a brief outline, not the fuller detail that lets an instructor teach the session again, and activities are written as separate activity plans, not as prompts in the plan. Keeping approved outputs unchanged is this guide's rule. 2.3 is synthesis; questions to the class follow reference 1 (sections 4.2 and 4.5) and reference 2 (step 4), their examples adapt those in reference 1 (section 4.5), and the line between a question and an activity rests on [[Active_Learning_guide.md]] 2.3. Every row in 2.4 is original; the rows show errors 1, 3, and 4, and errors 5 and 6 together, of reference 1 (Table 4.1-1).
- Section 3: in 3.1, opening messages follow reference 1 (section 4.2), reference 2 (presenting the plan), and reference 4 (setting expectations and explaining why); the opening follows reference 1 (sections 4.2, 4.3, and 4.10) and reference 2 (step 2); the lecture block follows reference 1 (sections 4.3, 4.3.1, 4.4, 4.5, and 4.6) and reference 2 (steps 3 and 4); the change of pace follows reference 1 (sections 4.4 and 4.5); the summary, remaining questions, and assignments and preview follow reference 1 (section 4.2) and reference 2 (steps 4, 5, and 6); handouts with gaps follow reference 1 (section 4.7), with the studies it reports described as it describes them; the two blocks that carry approved outputs are synthesis. The pipe-flow sample adapts reference 1 (Exhibit 4.7-1); all other samples are original. 3.2 follows reference 3 (the aims and the three suggestions) and reference 4 (three strategies), with product names replaced by general words; putting the additions in the Introduction is synthesis. In 3.3, the objectives follow reference 2 (steps 1 and 6) and reference 1 (Table 4.1-1, error 1, and the thought question in section 4.3.2); the order follows reference 1 (Table 4.1-1, errors 3, 4, and 5, and section 4.3.2, described in plain words because [[Active_Learning_guide.md]] 3.2 uses "inquiry-based learning" for another approach); the pacing states reference 1's figures (section 4.4) and repeats those of [[Active_Learning_guide.md]] without merging them. The pass line is synthesis built only from those figures: 15 minutes from [[Active_Learning_guide.md]] Step 5; 20 minutes from the upper end of the gap in reference 1 (section 4.4) and the aim reported in [[Active_Learning_guide.md]] Step 5; beyond 20 minutes, the user decides. Setting times and what to cut or add follow reference 2 (step 6) and reference 1 (section 4.7, the third way to fill a gap); the cut order, the rule for spare time, and the rules for placing approved outputs and recurring entries are synthesis. Sharing the plan and noting what happened afterward follow reference 2. The laboratory note narrows reference 1 (section 4.8), which concerns whole laboratory courses, to one session; that narrowing is synthesis. The definition of a large class comes from [[Prior_Knowledge_guide.md]] and [[Assessments_guide.md]].
- Section 4 and the Appendix: a synthesis of Sections 1-3 and of the inputs defined in the five earlier guides. Session length and room come from [[Active_Learning_guide.md]]; the session to plan, approved session plans, the session's week, and the next session's topic as inputs are original to this guide. Aligned and Feasible take their names from the earlier guides; Meaningful and Paced are original. The errors in reference 1 (Table 4.1-1) are caught as follows: error 1 by Aligned and Feasible; error 2 by Meaningful and the whole-plan check; error 3 by Aligned; error 4 by Meaningful; error 5 by Paced and the whole-plan check; error 6 by Paced and by Aligned's check of every objective. Both worked examples are original and continue those in the five earlier guides. The session lengths of 50 and 80 minutes, and all times in sample plans, are example values.
- Not used: from reference 1, the range of ten seconds to three minutes for an activity and its group sizes (section 4.4), because each approved activity plan sets both; the bonus points for the longest list (section 4.5), because a grade measures only how well work meets the LOs ([[Rubrics_n_Feedback_guide.md]] 2.1); the preparation-time target (section 4.9); the name "inquiry-based learning" (section 4.3.2); the design of laboratory courses (section 4.8 and Table 4.8-1) beyond the note in 3.3; and the other chapters and sections that reference 1 points to. From reference 2: the reason in step 3 that rests on learning styles; analogies, which only reference 2 names; the framing for graduate student instructors; and the center's consultations and additional resources. From reference 3: the section on the university's support teams. From reference 4: the university's attendance policy and the strategies "Design for active learning," "Create opportunities for collaboration," and "Check in with students." From reference 5: everything except the three column labels.
