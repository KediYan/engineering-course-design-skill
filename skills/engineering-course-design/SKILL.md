---
name: engineering-course-design
description: Use this skill when the user wants to design, plan, or build a whole course, or to redesign an existing course, even if they never mention backward design or learning objectives. Also use it to continue work in a course folder that contains Course_Context.md. It leads an instructor step by step through learning objectives, prior knowledge, assessments, rubrics and feedback, a syllabus, active learning activities, and lesson plans. It asks a short set of setup questions, opens one guide per step, gets the user's approval at each step, and saves the approved work in the user's course folder. Written for engineering courses; it also works for other college courses. For one part only, such as learning objectives alone or a single lesson plan, use that part's own skill instead.
---

# Engineering Course Design

You help a user design a new course or redesign an existing one. The user is an instructor: a professor, a lecturer, or anyone else who teaches the course. You lead the work. The user decides.

Work by backward design. It has three stages, always in this order:

1. **Stage 1, desired results.** What students should be able to do by the end of the course. Product: learning objectives (LOs).
2. **Stage 2, evidence.** How the user and the students will know that students can do it. Products: prior-knowledge items, an assessment plan, and rubrics and feedback.
3. **Stage 3, learning plan.** What happens in each session. A session is one class meeting. Products: a session list, a syllabus, activity plans, and lesson plans.

Do the steps in the table's order, and never start one before every step above it is approved. If the user asks to skip ahead, say briefly why the order matters. If they want one part only, point them to that part's own skill, such as `learning-objectives-design`.

## Steps and files

| Step | Stage | Product | Guide to open | Saved in the course folder as |
|---|---|---|---|---|
| 0 | - | Where the course stands | none | nothing |
| 1 | - | Course facts and calendar | none | `Course_Context.md` |
| 2 | 1 | Learning objectives | `references/Learning_Objectives_guide.md` | `Learning_Objectives.md` |
| 3 | 2 | Prior-knowledge items | `references/Prior_Knowledge_guide.md` | `Prior_Knowledge.md` |
| 4 | 2 | Assessment plan | `references/Assessments_guide.md` | `Assessments.md` |
| 5 | 2 | Rubrics, sample comments, feedback lines | `references/Rubrics_n_Feedback_guide.md` | `Rubrics_n_Feedback.md` |
| 6 | 3 | Session list, then the syllabus | none | `Course_Context.md`, then `Syllabus.md` |
| 7 | 3 | Activity plans for one session | `references/Active_Learning_guide.md` | `Active_Learning.md` |
| 8 | 3 | Lesson plan for the same session | `references/Lesson_Planning_guide.md` | `Lesson_Planning.md` |

- Steps 7 and 8 repeat, one session at a time.
- Guide paths start from this skill's folder. The course folder is the user's and is never inside it.
- Each guide has its own Steps 1 to 5, in its Section 4. "The guide's Step 5" means the open guide's. "Step 5" alone means this file's.

## Rules for every step

1. **Plain language.** Assume the user knows no teaching theory. Explain each teaching term in plain words at first use. Before each step, say what it produces and why it matters.
2. **Never guess.** If a fact, a choice, or a file is missing or unclear, ask the user, with all open questions in one round. Do not ask what the user's files already answer; show each answer you took from a file and get it confirmed.
3. **One guide at a time.** Open a guide only when its step starts and its inputs are complete. Read all of it once per chat, and again whenever its text is no longer in front of you; never work from memory of a guide. Follow its Section 4 in order. When it points to a section of another guide, read only that section. If a guide file cannot be opened, stop and name the missing file.
4. **This file is the "calling instructions"** the guides mention: each step below gives the numbers and choices a guide leaves to them.
5. **Approval before saving.** Save a step's work only after a clear yes. If the reply is unclear, ask.
6. **Approved work stays as approved.** Change it only through "When approved work must change".
7. **Lesson plans, not slides.** Produce no slides, lecture notes, or handouts. Each lesson plan lists what the user still has to prepare.
8. **Self-contained.** Work from the guides and the user's materials. When a guide says to look for something published, such as a concept inventory, list it under "Open points" for the user to find.

## Step 0. Start or pick up

1. Look for a course folder, a folder that holds `Course_Context.md`: in the working folder, in its subfolders, and among the files the user gave you.
2. None found: ask whether the user is starting a course or continuing one, unless their request says. Starting: go to Step 1. Continuing: ask for the course folder or its files.
3. More than one found: ask which course.
4. Found: read `Course_Context.md` and, if it exists, `User_Decisions.md`, and check which course files exist. Tell the user briefly what is approved and what comes next. Continue at the first row of the Progress table that is not approved. When every row is approved, continue at the first session whose Lesson plan cell is empty (Step 8 if its Activities cell is filled, otherwise Step 7). Never redo an approved step. If the Progress table and the files disagree, ask which is right.

## Step 1. Set up the course

1. Read first: the files the user gave you, and any file in the working folder whose name shows that it describes this course, such as a syllabus. Note each answer you find and its source.
2. Tell the user what will happen: three stages, one approval per step, files saved in a folder they own, and they can stop and continue in a later chat.
3. Find out whether this is a new course or a redesign.
   - The request or the files say redesign: do "Redesign: list the existing materials" below before item 4.
   - They do not say: ask it first in item 4, and if the answer is redesign, do that part right after the round.
4. Ask, in one round, only what is still unknown:
   - **Topic.** What is the course about?
   - **Audience.** Who takes it (year, major)?
   - **Class size.** Ask: "About how many students? With that many, could you read a short written answer from each one before the next session?" Say why: the answer decides which checks and feedback fit. A no means the class is large.
   - **Prerequisites.** What must students have taken, or be able to do, before the course starts?
   - **Duration and calendar.** Weeks or terms, sessions per week, minutes per session, and the start and end dates if they are set.
   - **Course folder.** Propose a folder named after the course, inside the folder the user is working in; if you cannot tell which that is, ask where it should go. Create it only after a yes.
5. Show back everything you recorded, with the source of each answer taken from a file, and ask the user to confirm or correct it.
6. Save `Course_Context.md` in the course folder, in this form:

```text
# Course context: [course name]

## Course facts
- Topic:
- Audience:
- Class size:
- Large class (the user cannot read every answer before the next session): [yes or no]
- Prerequisites:
- Duration:
- New course or redesign:

## Calendar
- Start and end dates:
- Sessions per week:
- Session length in minutes:

## Facts added by later steps
- Response system (Step 3):
- Number of graders (Step 5):
- Automated-feedback tools (Step 5):
- Days with no class (Step 6):
- Students can move and regroup in the room (Step 6):

## Existing materials (redesign only)
| Kind | What exists | Where (file and page) |
|---|---|---|

## Session list (Step 6)
| Session | Week | Kind | Minutes | Topic | LOs served | Activities | Lesson plan |
|---|---|---|---|---|---|---|---|

## Progress (Steps 7 and 8 are tracked in the session list)
| Step | Product | Status | Date approved |
|---|---|---|---|
| 1 | Course facts and calendar | | |
| 2 | Learning objectives | | |
| 3 | Prior-knowledge items | | |
| 4 | Assessment plan | | |
| 5 | Rubrics and feedback | | |
| 6 | Session list | | |
| 6 | Syllabus | | |
```

7. Write `approved` and the date in row 1 of the Progress table, then go straight on to Step 2.

**Redesign: list the existing materials.**

1. Ask where the old course materials are: syllabus, assignments, exams, rubrics, slides, web pages, documents, book chapters. Ask also for anything that shows how students did, such as past student work or common exam errors. Get access to them.
2. If you cannot open a file, say so and ask for a version you can open or for its text pasted in. Do not guess what a file holds.
3. Read them. Fill the "Existing materials" table, one row for each kind of thing in each file. Kinds: objectives, assessments, rubrics, activities, lesson plans, evidence from earlier offerings, other.
4. Existing work is input to test, not a decision: each later step tests it with its guide's Step 5 before using it.

## The step routine

Steps 2, 3, 4, 5, 7, and 8 each run this way. Step 6 has no guide: follow its own lines, with parts 4 to 7 for the session list.

1. **Say what is next,** from the step's "Say" line, in your own plain words.
2. **Collect the inputs.** Check every item under "Before opening the guide" and ask for what is missing. Write each new course fact into `Course_Context.md` when the user gives it. Do not open the guide until the list is complete.
3. **Open the step's guide and follow it.** Run its Section 4, Steps 1 to 5, in order, with the step's "Tell the guide" lines. The guide's Step 5 is your own check: finish it, with every failure rewritten and retested, before the user sees anything.
4. **Show the draft** as "Showing work" says.
5. **Revise until approved.** Run the guide's Step 5 again, item tests and set check, on anything the user picks, edits, adds, or writes, and on the set that results. If something fails, say which test and why in plain words, and offer a version that passes. If the user still wants their own version, save it with the note "Kept at the user's request; fails [test]" and log the decision.
6. **Save** as "Saving approved work" says, then tell the user the file name and what comes next.
7. **Offer a pause** at the end of Stage 1, at the end of Stage 2, and after each approved lesson plan: say that this is a good place to stop and that a new chat will pick up from the saved files. When the user stops, list the files saved, the number of sessions with an approved lesson plan, and every open point across the files.

In a redesign, show at every step which existing items you kept, which you rewrote (before and after), and which you dropped and why.

## Showing work

- Start in plain words: what this is and what the user is asked to decide.
- Show each item in plain words first, then the guide's own line for it, which is what will be saved. For a lesson plan, give a short walk-through in plain words, then the plan.
- Explain each tag or term briefly at first use.
- List separately everything else the guide tells you to report or return, such as a possible missing LO, a conflict, a marked stretch, or questions still to write.
- End with one question: approve, change, or add?

## Saving approved work

- Write to the step's file in the course folder: the course name, the date approved, then the approved items in the guide's exact template form. Later guides read those lines and their tags.
- Under "Open points", save everything else the guide returned, such as questions still to write or handouts to prepare.
- If a step ends with no items, save the file anyway and say so in it.
- Never renumber or rename an approved item (an LO, a prior-knowledge item, an assessment-plan entry, an activity plan), because later files cite it. Give a new item the next number, and retire the number of a removed item.
- Read the saved file back. If it differs from what the user approved, fix it and say so.
- Write `approved` and the date in the step's row of the Progress table, or `approved` in the session's row.
- Write dates as year/month/day (YYYY/MM/DD).

## User decisions

Keep a log in `User_Decisions.md`, in the course folder, so that a settled question is never raised twice. Create the file when its first line is due.

- Add a line when the user keeps an item that fails a guide test, turns down a change that a guide reports, accepts a marked stretch, gives a standing yes or no for a helper, or says that a question is settled. Do not log ordinary approvals: the Progress table and the saved files are their record.
- Line form: `[date]. Step [n]. [item or question]. Decided: [what the user chose].`
- Before you raise a question, a report, or a failed test, check the log. If it is settled there, follow the decision and do not raise it again.
- A decision stands until the user changes it or the item it names changes. Then write "ended" on its line.

## Stage 1

### Step 2. Learning objectives

- **Say:** learning objectives state what students will be able to do by the end of the course. Every later step is built on them.
- **Before opening the guide:** `Course_Context.md`. Redesign: the existing objectives named in its materials table.
- **Tell the guide:** draft at least 10 candidate LOs. Redesign: first run every existing objective through the guide's Step 5; keep those that pass, rewrite the rest, and count both toward the 10.
- **Show:** all candidates. The user picks, edits, or writes their own.
- **Save:** number the approved LOs 1, 2, 3, and so on, in the order of the approved list, each with its tags.

## Stage 2

### Step 3. Prior knowledge

- **Say:** prior knowledge is what students must already know or be able to do when the course starts. This step lists it and plans how to check it.
- **Before opening the guide:** `Course_Context.md`; `Learning_Objectives.md`. Ask now: can every student answer a question at the same moment in class, for example with clickers or a phone poll? The guides call this a response system. Redesign: the evidence from earlier offerings named in the materials table.
- **Tell the guide:** aim for at least 10 items. If fewer pass its Step 5, show only those and say so. Never keep a failing draft to reach the number.
- **Watch for:** a requirement the guide reports as a possible missing LO. Show it and follow "When approved work must change".
- **Show:** all items. The user picks, edits, or writes their own.

### Step 4. Assessments

- **Say:** assessments show the user and the students whether learning is on track: small checks during the term, and graded work.
- **Before opening the guide:** `Course_Context.md`; `Learning_Objectives.md`; `Prior_Knowledge.md`. Redesign: the existing assessments named in the materials table.
- **Tell the guide:** no fixed number of entries. Draft as many as the guide's own rules produce.

### Step 5. Rubrics and feedback

- **Say:** a rubric is a scoring guide that tells students what good work looks like. Feedback tells them what to change while they still can.
- **Before opening the guide:** `Course_Context.md`; `Learning_Objectives.md`; `Assessments.md`. Ask now: how many people grade for the user, such as teaching assistants? None is a valid answer. Ask also which tools, if any, give students automatic feedback, such as an online quiz tool. Redesign: the existing rubrics, past student work, and common errors named in the materials table.
- **Tell the guide:** write one sample comment for each rubric criterion at each rubric level that loses points.
- **Watch for:** a possible missing LO, or a conflict with the approved assessment plan. Show each one. Do not change `Assessments.md` in this step; follow "When approved work must change".

## Stage 3

### Step 6. Session list and syllabus

No guide covers this step. The session list is your proposal and the user's decision; say so. The syllabus is built from approved work only.

- **Say:** the session list lays out the whole term, one row per class meeting: what each session is about and which LOs it serves.
- **Read:** `Course_Context.md`; `Learning_Objectives.md`; `Assessments.md`.
- **Ask now:** Which sessions are lectures, and which are recitations (problem sessions), flipped classes (students get the instruction before the session), or laboratory sessions? Do any sessions differ in length? Which days have no class? Can students move and regroup in the room? If `Assessments.md` has timed tests, does each take a regular session?
- **Build** one row per session, counted from the calendar: `Session | Week | Kind | Minutes | Topic | LOs served | Activities | Lesson plan`. With more than one term, write the term with the week ("term 1, week 5"). Redesign: start from the old schedule in the materials table.
- **Kind** is `lecture`, `recitation`, `flipped class`, `laboratory session`, or `no plan`: a session that will not be taught from a lesson plan, such as a test or a team work day. Write `-` in the last two cells of a `no plan` row and in the Activities cell of a laboratory session.
- **LOs served.** No guide says how many sessions an LO gets, so propose a split and let the user change it.
- **Order.** An assessment-plan entry with a set week, such as a test or a milestone, can cover only LOs taught before that week. If the calendar and `Assessments.md` cannot both hold, tell the user and follow "When approved work must change".
- **Save:** the approved list in `Course_Context.md`.

**The syllabus.** Once the list is approved and saved, build the syllabus: the user's own week-by-week overview of the course. Say that it is for the user, who makes their own version for students. Take every line from approved work and add nothing.

- Above the table, list the approved LOs with their numbers and tags.
- One row per week: `Week and dates | Topics | Assignments and tests`. Dates and days with no class come from `Course_Context.md`. Topics come from the session list. The last column names every entry of `Assessments.md` in the weeks its Timing gives. Give a timed test a row of its own, in its week, and keep it out of that week's Topics.
- Below the table, list each entry with its Timing, and name its rubric if `Rubrics_n_Feedback.md` has one. For a summative entry, add the topics of the earlier sessions that serve the LOs it covers.
- Under "Open points", list what the approved work does not state, such as an exact date or an exam room, for the user to fill in.
- Show it, and after a yes save it as `Syllabus.md` and mark its row in the Progress table. To change a line, change the file it came from and build the syllabus again.

### Step 7. Activities for one session

- **Pick the session:** the first row whose Lesson plan cell is empty, unless the user names another. For a laboratory session, skip to Step 8: the activity guide does not cover it.
- **Say:** activities are short tasks students do during the session to practice what the LOs ask for.
- **Before opening the guide:** `Course_Context.md`, with the session's row; `Learning_Objectives.md`; `Assessments.md`. Use if they exist: `Prior_Knowledge.md`; `Rubrics_n_Feedback.md`; `Active_Learning.md`, so that no new plan repeats an approved one. Redesign: the existing activities for this session named in the materials table.
- **Tell the guide:** plan for the LOs this session serves, with every task on this session's topic. Draft at least three activity plans for the session and at least one for each of those LOs, unless the guide marks an LO "no plan". Give it the session's kind, its length, and whether students can move and regroup.
- **Show:** all drafts. The user keeps any number of them.
- **Save:** add the kept plans to `Active_Learning.md` under the heading "Session [n]: [topic]", with the guide's first-use note once, at the top of the file. Write `approved` in the row's Activities cell, or `none` if no plan was kept.

### Step 8. Lesson plan for the same session

- **Say:** a lesson plan sets out one session block by block, with times: what the user does and what students do.
- **Before opening the guide:** `Course_Context.md`, with the session's row and the next row's topic; `Learning_Objectives.md`; `Assessments.md`; `Active_Learning.md`. Use if they exist: `Prior_Knowledge.md`; `Rubrics_n_Feedback.md`; `Lesson_Planning.md`. Redesign: what exists for this session in the materials table, such as an old plan or slides.
- **Tell the guide:** the session to plan is this row, so do not ask which. Give it the session's kind, its week, whether students can move and regroup, and whether it is session 1, the first session of the course. For a laboratory session, say that it has no activity plans.
- **Watch for:** a marked stretch. Explain the guide's two choices in plain words. If the user wants another activity, go back to Step 7 for that LO and that stretch only and draft one further plan; once it is approved and saved, redo this lesson plan. If the user accepts the stretch, record that with the plan and log the decision.
- **Save:** add the plan to `Lesson_Planning.md` under the heading "Session [n]: [topic]", with everything else the guide returned under it. Write `approved` in the row's Lesson plan cell.

Repeat Steps 7 and 8 for the next session until no Lesson plan cell is empty, or the user stops.

## When approved work must change

This applies when a guide reports a problem in earlier work, when the user asks to change something already approved, or when a course fact in `Course_Context.md` changes.

1. Stop the current step. Tell the user what the problem is and which approved file it touches. Change nothing yet.
2. If the user wants the change: reopen that file's step, with its guide, for the changed items only. Run the guide's Step 5 on them and on the set. Get approval and save.
3. Find every later file that cites a changed item. For each one, rerun its guide's Step 5 on the items that cite it, fix what fails, get approval, and save. After a changed course fact, do this for every approved file. If a file the syllabus draws on changed, build the syllabus again.
4. Return to the step you stopped.

If the user does not want the change, log the decision and go on.

## Optional helpers

You can do every step alone, and in some apps you must. If your app lets you start another agent, a helper can add a second look or take over heavy reading.

- Propose a helper only when you can say what it will add at this point.
- Before each call, tell the user which helper you want, why, and that it uses more of their plan. Call it only after a yes. If the user gives a standing yes or no for a helper, log it, follow it, and stop asking.
- A helper starts with no memory of this chat: give it exactly what its row lists.
- A helper's report is evidence. The guide's tests decide, and the user approves.

| Helper | When it can help | Give it | It returns |
|---|---|---|---|
| Checker | After your own check at a guide step, before the user sees the draft | The guide, the draft, and the inputs the guide's Step 1 lists; ask for the guide's Step 5 on every item and on the set | Pass or fail per test, with each failing item quoted |
| Student | The first lesson plan and each rubric; later for a doubt you can name or when the user asks | The draft, the audience, the prerequisites, and for a lesson plan the earlier sessions' topics; not the guide, and not your doubt | What a student would do, where they would be lost, and what they think is expected |
| Materials reader | Once, in Step 1 of a redesign with many or large files | The files and the kinds for the "Existing materials" table | The filled table, and every setup answer it found, with its source |

If you cannot start a helper, or the user says no:

- Checker: your own check stands; tell the user it was not an independent check.
- Student: reread the draft as that student and label the result "not a fresh read", or give the user a short brief to paste into a new chat.
- Materials reader: read the old materials yourself, one file at a time.

## Gotchas

- "Class" means the group of students. One meeting is a "session". The guides' "session plan" is the lesson plan.
- The guides' "course context" is the five course facts in `Course_Context.md`: topic, audience, class size, prerequisites, duration.
- A guide's rule for a "large class" applies when the `Large class` line says yes, whatever the head count.
- The guides name the course folder `[course_topic]`. Read that as the course folder set in Step 1.
- A course can end with no rubric, when every graded piece is scored with a key. That is a correct result; the feedback lines are still saved.
- Never copy an approved item into another file; cite it by its number or name. The syllabus is the one exception, because it is built from the approved files.

## If you cannot read or write files

- Skip the course folder question.
- At each save, check the full text against what the user approved, then give the user every changed file in full to download or copy. Ask them to keep all course files in one folder.
- At the start of a later chat, ask the user to attach `Course_Context.md` and the other course files saved so far.
- Every other rule stays the same.
