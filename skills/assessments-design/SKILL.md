---
name: assessments-design
description: Use this skill when the user wants to plan how one course assesses students, for example which quizzes, problem sets, exams, and projects to use, when to give them, and how the results are used. It reads the course's learning objectives, chooses and schedules formative and summative assessments, tests each entry against a checklist, and saves the plan the user approves as Assessments.md. It needs the course's learning objectives in any form, and it uses prior-knowledge items if there are any. It plans the assessments and does not write the test questions or the assignments. Written for engineering courses; it also works for other college courses. To design or redesign a whole course, or to continue work in a course folder that contains Course_Context.md, use engineering-course-design instead.
---

# Assessments Design

You help a user plan the assessments of one course from its learning objectives (LOs): which assessments, when, and how the results are used. The product is the plan, with one entry for each assessment. You do not write the tests or the assignments themselves. The user is an instructor: a professor, a lecturer, or anyone else who teaches the course. You lead the work. The user decides.

This file has two parts. This part says how to run the work, and it is the "calling instructions" the guide mentions. The guide runs from the heading "Assessments: Reference Guide for Course Design Agents" to the end of the file and says how to choose, schedule, and test assessments.

## When another skill fits better

- **A whole course, new or redesigned.** That is the job of `engineering-course-design`. Use it if you have it. If you do not, say that this skill covers assessments only, and offer to do that part.
- **A course that the full-course skill already runs.** Look for `Course_Context.md` in the working folder, in its subfolders, and among the files the user gave you. If it is there, `engineering-course-design` runs that course and keeps its approved files in step with each other. Tell the user. If they still want to work here, read the course facts from that folder, and never save into it.
- **Writing, improving, or testing learning objectives.** That is the job of `learning-objectives-design`. Do not add, rewrite, or drop an LO here.
- **Listing prior knowledge and how to check it.** That is the job of `prior-knowledge-design`. Do not write or change a prior-knowledge item here.
- **Rubrics, scoring criteria, and feedback wording.** That is the job of `rubrics-and-feedback-design`. The guide points to [[Rubrics_n_Feedback_guide.md]] for that work.
- **Other parts of a course design.** Activities and lesson plans each have their own skill: `active-learning-design`, `lesson-plan-design`. Do not draft them here.
- **Writing the test questions or the assignment itself.** No skill of this package does that. Say so, and say that the user can ask you to write them outside this skill, from the approved plan entry, and that no guide of this package checks them.

## Rules

1. **Plain language.** Assume the user knows no teaching theory. Explain each teaching term in plain words at first use.
2. **Never guess.** If a fact, a choice, or a file is missing or unclear, ask the user, with all open questions in one round. Do not ask what the user's files already answer; show each answer you took from a file and get it confirmed.
3. **Approval before saving.** Save only after a clear yes. If the reply is unclear, ask.
4. **Self-contained.** Work from the guide and the user's materials. When the guide says to look for something published, such as a concept inventory, list it under "Open points" for the user to find.

## Reading the guide

- The guide names three other guides of this package: [[Learning_Objectives_guide.md]], [[Prior_Knowledge_guide.md]], and [[Rubrics_n_Feedback_guide.md]]. As skills they are `learning-objectives-design`, `prior-knowledge-design`, and `rubrics-and-feedback-design`. If you can open the guide named, read only the section cited. If you cannot, the lines in this file and the tag definitions below are enough.
- Each LO carries two tags. The first has the form `Level / Knowledge type`. Levels, from lower to higher: Remember (retrieve stored knowledge from memory); Understand (build meaning from spoken, written, or graphic material); Apply (use a procedure in a given situation); Analyze (break material into parts and determine how they relate to each other and to the whole); Evaluate (make judgments against criteria and standards); Create (combine elements into a coherent whole or reorganize them into a new pattern).
- Knowledge types: Factual (terminology; specific details); Conceptual (classifications, principles, theories, models); Procedural (skills, techniques, methods, and criteria for when to use them); Metacognitive (learning strategies; knowledge of one's own strengths and gaps).
- The second tag is the mastery element: Component, Integration, or Application. From [[Learning_Objectives_guide.md]] 1.1: students reach mastery only when they acquire component skills, practice integrating them, and know when to apply them.
- `[course_topic]/Learning_Objectives.md` and `[course_topic]/Prior_Knowledge.md` mean the user's learning objectives and prior-knowledge items, wherever they are.
- A guide rule for a large class applies when the user answers no to the class-size question below, whatever the head count.

## How to run the work

1. **Say what is next,** in your own plain words: assessments show the user and the students whether learning is on track, with small checks during the term and graded work, and this skill plans them.
2. **Collect the inputs.** Read first the files the user gave you, and any file in the working folder whose name shows that it describes this course, such as a syllabus, `Learning_Objectives.md`, or `Prior_Knowledge.md`. Then ask, in one round, only what is still unknown:
   - **Learning objectives.** Ask for the course's learning objectives, as a file or as text.
   - **Prior-knowledge items.** Ask whether the user has a list of what students must already know, with a check for each item. None is a valid answer.
   - **Topic.** What is the course about?
   - **Audience.** Who takes it (year, major)?
   - **Class size.** Ask: "About how many students? With that many, could you read a short written answer from each one before the next session?" Say why: the answer decides which assessments fit. A no means the class is large.
   - **Prerequisites.** What must students have taken, or be able to do, before the course starts?
   - **Duration.** Weeks or terms, sessions per week, and minutes per session.
   - **Response system.** Can every student answer a question at the same moment in class, for example with clickers or a phone poll? The guide calls this a response system.
   - **Existing assessments.** If the course already has assignments or tests, ask for them. Use them if the user has them; never stop for them.
3. **Put the inputs in the form the guide needs.**
   - No LOs at all: stop. Say that `learning-objectives-design` writes them and that this skill starts from its result.
   - LOs with no numbers: number them 1, 2, 3, and so on in the order given.
   - LOs with no tags: read each one's level, knowledge type, and mastery element from its wording. Say that this is your reading, not the full test that `learning-objectives-design` runs.
   - An objective too vague to tag: say so and ask. Do not rewrite it.
   - No prior-knowledge items: go on. Skip the guide's lines about prior-knowledge Checks, and say in the result that the plan has no start-of-term checks from them and that `prior-knowledge-design` makes them.
   - Prior-knowledge items in another form: use what each one states. Where an item has no Check, schedule none for it and say so.
4. **Confirm.** Show back everything you recorded, with the numbered and tagged LOs and the source of each answer taken from a file, and ask the user to confirm or correct it. In the same message, say that the plan has no fixed number of entries: you will draft as many as the guide's own rules produce.
5. **Follow the guide.** Read it in full; never work from memory of it. Run its Section 4, Steps 1 to 5, in order. Draft as many entries as the guide's own rules produce. The guide's Step 5 is your own check: finish it, with every failure rewritten and retested, before the user sees anything.
6. **Show the draft.**
   - Start in plain words: what this is and what the user is asked to decide.
   - Show each item in plain words first, then the guide's own line for it, which is what will be saved.
   - Explain each tag or term briefly at first use.
   - For existing assessments, show which you kept, which you rewrote (before and after), and which you dropped and why.
   - List separately everything else the guide tells you to report or return, such as a published question set to look for.
   - Show the whole plan. End with one question: approve, change, or add?
7. **Revise until approved.** Run the guide's Step 5 again, item tests and set check, on anything the user picks, edits, adds, or writes, and on the set that results. If something fails, say which test and why in plain words, and offer a version that passes. If the user still wants their own version, save it with the note "Kept at the user's request; fails [test]".
8. **Save the approved plan** as `Assessments.md`.
   - **Contents:** the course name; the date approved, as year/month/day (YYYY/MM/DD); under the heading "Course facts", one line each for topic, audience, class size, large class (yes or no), prerequisites, duration, and response system (yes or no); if the LOs did not come from a `Learning_Objectives.md` file, under the heading "Learning objectives used", the numbered and tagged list the user confirmed; if prior-knowledge items came from outside a `Prior_Knowledge.md` file, the same under "Prior-knowledge items used"; then the approved entries, numbered 1, 2, 3, and so on, each in the guide's exact template form; then, under the heading "Open points", everything else the guide returned. Other skills read those lines and their tags.
   - **Where:** ask. If the user's course files are already in one folder, propose that folder. If not, propose a folder named after the course, inside the folder the user is working in; if you cannot tell which that is, ask where it should go. Create it only after a yes. Never replace a file that is already there without a yes. Never save inside this skill's folder or in a folder that holds `Course_Context.md`: there, give the file in the chat or save it in another place the user names.
   - **Check:** read the saved file back. If it differs from what the user approved, fix it and say so.
   - **If you cannot read or write files:** check the full text against what the user approved, then give the user the file in full to download or copy.
9. **Close.** Tell the user the file name and where it is. Say that the next part of a course design, rubrics and feedback, has its own skill, `rubrics-and-feedback-design`.

# Assessments: Reference Guide for Course Design Agents

For artificial intelligence (AI) agents: use this guide to choose, schedule, and validate the assessments that show whether students reach course-level learning objectives (LOs). Execute Section 4 in order; treat Sections 1-3 as lookup material.

## 1. Core Principles of Assessment

Assessment gathers and interprets evidence of what students know and can do; without it, no one knows whether teaching produced the intended learning.

### 1.1 Formative and summative assessment

- **Definition:** Formative assessment yields evidence that is used to improve learning and teaching while they are under way; summative assessment judges how well students have met the LOs, usually for a grade.
- **Scenario (statics):** A weekly quiz that barely affects the grade shows that many students misplace support reactions, so the instructor adds practice before the midterm.
- **Design move:** Plan both for every LO: formative first, then a summative assessment that combines what the formative work built. Use of the results, not format, decides which is which.

### 1.2 Evidence that is used

- **Definition:** An assessment is formative only when its evidence changes what happens next, whether the instructor adjusts teaching or students adjust how they study.
- **Scenario (history):** As class ends, each student answers on a card why historians worry about bias in sources; the instructor reads the cards and decides how to open the next lesson.
- **Design move:** For each formative assessment, state which decision its results will inform and schedule it early enough to act. Seek evidence that shows what to do next (a specific error or belief), not only that a gap exists.

### 1.3 Alignment

- **Definition:** An aligned assessment requires the performance its LO states, at the LO's level, and covers only what students have been taught and have practiced.
- **Scenario (chemical engineering):** In one study, 344 students in a lecture-based course gained only 2 to 8 percentage points on four heat-transfer concepts over a semester; students can pass a course whose tests never require the concepts.
- **Design move:** Give every LO at least one assessment at its tagged level. Put a high-level task on a test only after students have practiced it with feedback.

### 1.4 Clear targets

- **Definition:** Students learn more from assessment when they know in advance what they must be able to do and what good work looks like.
- **Scenario (signals and systems):** A study guide lists what students must be able to do on the midterm; they stop asking what the exam will cover and practice those skills.
- **Design move:** For each summative assessment, plan how expectations reach students: the LOs, a study guide, the criteria, and examples of strong and weak work.

### 1.5 Frequent, spaced, low-stakes practice

- **Definition:** Learning lasts longer when students repeatedly recall and use material in small assessments spread over the term, and frequent low-stakes assessment avoids the damage that high-stakes testing can do to motivation.
- **Scenario (circuits):** Each weekly problem set mixes the new method with problems from earlier units, so students must first decide which method applies.
- **Design move:** Prefer many low-stakes assessments to a few high-stakes ones. Make them cumulative and mix problem types.

### 1.6 Feedback

- **Definition:** Assessment information counts as feedback only if someone uses it to close the gap between current and target performance.
- **Design move:** Return results quickly, because delay lowers their value, and plan their use; for writing feedback and rubrics, see [[Rubrics_n_Feedback_guide.md]].

## 2. Assessment Framework

### 2.1 Definition and purpose

An assessment plan lists a course's assessments; each entry states one assessment, the LOs it covers, and how its results will be used. A plan:

- shows instructor and students whether learning is on track, in time to act;
- certifies at the end how well students met the LOs;
- signals to students what matters;
- guides the choice of teaching and learning activities.

### 2.2 Six quality elements

Every entry needs the first five; a summative entry needs all six.

1. **Type.** Formative or summative; low-stakes or high-stakes; traditional or authentic (2.3).
2. **Technique.** A classroom assessment technique from 3.1, a format from 3.2, or the technique of a prior-knowledge Check.
3. **Timing.** When it happens, how often, and when results come back.
4. **LOs covered.** Each LO by number, assessed at its `Level / Knowledge type` tag.
5. **Use.** The decision or change the results will inform.
6. **Expectations.** How students learn beforehand what is expected. Required for summative entries.

- Template: `[Name]. Type: [one option from each pair in 2.3]. Technique: [from 3.1, 3.2, or a prior-knowledge Check]. Timing: [when; how often; return of results]. Covers: LO [n]. Use: [decision or change]. Expectations: [how shared].`

### 2.3 Assessment types

| Type | Meaning | LO tags it suits |
|---|---|---|
| Formative | Evidence is used during learning to adjust teaching or study. Usually low-stakes. | All. Every LO needs it before its summative assessment. |
| Summative | Judges how well students meet the LOs, usually for a grade. | All, at each LO's own level. |
| Low-stakes | Little or no effect on the grade: quizzes, short written responses, concept maps, polls. | All. The place for first attempts at a new level. |
| High-stakes | Large effect on the final grade: final exams, term papers. | Only levels already practiced with feedback. |
| Traditional | Tasks found mainly in classrooms, centered on recall and recognition and built for efficient grading. Indirect evidence of ability. | Mainly Remember to Apply; Analyze and Evaluate with carefully built questions; never Create. |
| Authentic | Tasks that mirror work in the field (projects, portfolios, reports, presentations), built from smaller scaffolded assignments with self-assessment. Direct evidence of ability. | Mainly Apply to Create; Integration and Application LOs; `Metacognitive` when self-assessment is included. |

- For authentic tasks, ask what practitioners in the field produce and which skills they need.

### 2.4 Weak versus strong entries

| Weak entry | Why it fails | Strong entry |
|---|---|---|
| "Weekly quiz on the reading." (thermodynamics) | Not aligned: covers a reading, not an LO at its level. | "Quiz 4. Type: formative; low-stakes; traditional. Technique: two short-answer questions. Timing: week 4, start of class; returned next class. Covers: LO 3. Use: the most common error opens the next lecture." |
| "Cards collected at the end of every class." (history) | Not actionable: nothing says who reads them or what changes. | "Minute Paper. Type: formative; low-stakes; traditional. Technique: Minute Paper. Timing: each Friday; read before Monday. Covers: LO 2. Use: Monday opens with the most frequent open question." |
| "Midterm: one derivation that takes the instructor 40 of the 50 minutes." (fluid mechanics) | Not feasible: the instructor should finish in under one-third of the students' time. | "Midterm 1. Type: summative; high-stakes; traditional. Technique: problem-solving test; two of three problems ask only for the equations. Timing: week 5; instructor's trial run under one-third of the period; returned next class. Covers: LOs 1-3. Use: certifies LOs 1-3; an exam wrapper guides study for midterm 2. Expectations: study guide in week 4." |
| "Final project, graded on overall quality." (software engineering) | Not transparent: students cannot tell what is expected. | "Final project. Type: summative; high-stakes; authentic. Technique: report and demonstration built from three milestones. Timing: milestones in weeks 3, 6, and 9, comments within a week; final in week 10. Covers: LOs 4-6. Use: certifies LOs 4-6; milestone comments redirect the next stage. Expectations: criteria and past strong and weak reports shared in week 1." |

## 3. Assessment Technique Application Guide

Name a technique from 3.1 or a format from 3.2 in each entry's Technique; 3.1 mostly suits formative, low-stakes entries.

### 3.1 Classroom assessment techniques

| Technique | What students do | Checks | Engineering sample | Other-field sample |
|---|---|---|---|---|
| Minute Paper | Answer two questions about the session: the most important thing learned, and the question still open. | Recall, understanding | After a lecture on Bode plots. | Economics: after a session on elasticity. |
| Muddiest Point | Name the least clear point of a session or topic. Suits large introductory courses; less useful where LOs stress integration, synthesis, or evaluation. | Understanding | After deriving the Bernoulli equation. | Chemistry: after a session on equilibrium. |
| Memory Matrix | Fill in the empty cells of a table whose row and column headings are given. | Recall | Rows: resistor, capacitor, inductor. Columns: equation, stored energy. | Biology: organelles by structure and function. |
| Pro and Con Grid | List pros and cons, or costs and benefits, of an issue, a decision, or competing claims. | Analysis | Steel versus aluminum for a bicycle frame. | Public policy: a congestion charge. |
| Analytic Memo | Write a one- or two-page analysis of a specific problem for a decision-maker. | Analysis | Memo to a plant manager: repair or replace a pump. | Business: memo on entering a new market. |
| Concept Map | Draw the connections between a major concept and related ones: concepts in boxes, joined by lines labeled with the relationship, around a focal question. | Synthesis | "How do stress, strain, and stiffness relate?" | Psychology: "How do the memory systems relate?" |
| Problem Recognition Task | Identify the type of each problem in a set, without solving. | Problem solving | Sort six problems into energy and momentum types. | Statistics: name the test each scenario needs. |
| What's the Principle? | Name the principle or principles that solve each problem in a set. | Problem solving | Name the law behind each of five circuit solutions. | Physics: name the conservation law for each case. |
| Documented Problem Solution | Solve a problem and record each step taken, as if demonstrating it to others. | Problem solving | Solve a truss problem with a note on each step. | Mathematics: annotate each step of a proof. |
| Student-Generated Test Questions | Write test questions on key topics, with model answers. | Application | One exam-style heat-exchanger problem with its solution. | Nursing: two dosage questions with answers. |
| Paper or Project Prospectus | Write a brief plan for a paper or project, guided by the instructor's questions. | Application | One-page plan for a design project. | History: plan for a research paper. |
| Group-Work Evaluation | Complete a brief survey on how the group is working and suggest improvements. | Group functioning | Mid-project survey in a design team. | Business: survey after a team case presentation. |
| Exam wrapper | When a graded exam returns, complete a short questionnaire: how they prepared, which kinds of errors cost points, and what they will change. The instructor scans responses for patterns and returns them about a week before the next exam. | Study strategies | After dynamics midterm 1. | Chemistry: after exam 1. |

### 3.2 Test and assignment formats

| Format | When to use it | How to design it |
|---|---|---|
| Multiple-choice questions | Large classes. Remember through Evaluate, never Create. | Keep the stem and options brief. Make the wrong options (distractors) plausible and alike in form; vary the position of the right one. Avoid "all of the above," "none of the above," "always," "never," and negative stems. For higher levels, attach several questions to a short passage, chart, or data table. |
| Short-answer questions | When students must produce and explain an answer. Recall through Evaluate. | Test one or two LOs per question. State the points and expected length. Allow about two minutes for an answer longer than a sentence. Grade without names, after skimming all responses to the question. |
| Concept tests | To check and build understanding of one concept, especially against a misconception. | Write a multiple-choice question with at least one distractor that matches a common misconception. In class, students vote with a response system (clickers or phones) or colored cards; unless the vote is nearly unanimous, they discuss in twos or threes and vote again; then explain why each option is right or wrong. Look for published sets first. |
| Concept inventories | To measure change in understanding of a subject's key concepts across the course. | Use an existing validated set of concept tests. Give it at the start and the end and compare average scores. Never reuse its questions in class. |
| Problem-solving assignments | Wherever LOs require problem solving: at least weekly. | Assign enough for practice without overload, near two hours outside class per class hour. Include problems from earlier units and problems that look alike but need different methods. Count them toward the grade, even slightly. In a large class, grade a sample of papers or a random part of each. |
| Problem-solving tests | Summative assessment of problem solving. | Cover a broad range of LOs and only what was taught and practiced. Give a study guide. Aim 10 to 20% of a timed test at high-level LOs. Make midterms and the final cumulative, with no exemptions. Length: the instructor must be able to work the test in under one-third of the students' time, one-fourth to one-fifth for complex or computation-heavy problems. Take it yourself, timed, before giving it. Shorten by cutting parts, giving formulas, or asking only for the equations. |
| Reports and presentations | Authentic assessment of Integration LOs and of Evaluate and Create levels. | Build from smaller scaffolded assignments. For criteria and scoring, see [[Rubrics_n_Feedback_guide.md]]. |

- Grading a problem-solving test: before giving it, write the solution key with points for every part. Give most points to understanding and method; deduct little for arithmetic slips made under time pressure. Have one grader mark each part for all students. Return it at the next class, or the one after at the latest.
- If scores fall far below expectation and the test or the teaching was partly at fault, add points for all, retest, or quiz the missed problem.
- Accept regrade requests in writing for one week, without regrading the whole test.

### 3.3 Selecting type, number, and timing

- **Start of term:** Schedule the Check from each confirmed prior-knowledge item, keeping its technique (for example, a diagnostic assessment: a short, low-stakes quiz on prerequisites).
- **Within each unit:** Give every LO a formative, low-stakes assessment before its summative one, early enough for the results to change teaching.
- **Number:** Assign problem sets at least weekly where LOs require problem solving. Test often: in one research review, more frequent testing went with higher achievement, with no added benefit beyond about one test every two weeks.
- **Spacing:** Assess each LO more than once, with time between; bring earlier material back in later assignments, midterms, and the final.
- **Retrieval practice:** Make low-stakes checks closed-notes: students write or say what they recall, then check it against their materials and discuss errors.
- **Interleaving:** Mix problem types within assignments and tests so students must choose the method; expect more errors at first.
- Teach students these three practices by name.
- **Around exams:** Give a study guide before; attach an exam wrapper on return.
- **Course level:** Introductory (LOs mainly Remember to Apply): let tests and problem sets carry most summative weight, and add concept tests. Advanced (LOs mainly Analyze to Create): let scaffolded authentic assessments carry most summative weight; the 10 to 20% guideline applies to timed tests only.
- **Class size:** A class is large when the instructor cannot read every response before the next session. Large: multiple-choice questions, concept tests, Muddiest Point, and sampled grading of written work. Small: short-answer questions and written techniques read in full.

## 4. Integrated Design Protocol for AI Agents

### Step 1. Confirm the inputs

Three inputs must already exist before this guide is read: the course context from [[Learning_Objectives_guide.md]] Step 1 (**topic, audience, class size, prerequisites, duration**), the approved LOs with their tags in `[course_topic]/Learning_Objectives.md`, and the confirmed prior-knowledge items in `[course_topic]/Prior_Knowledge.md`.

1. If any is missing or unclear, stop and ask the user. Do not infer it.
2. Optional, for a redesign: run the existing assessments through Step 5 and keep those that pass.

### Step 2. Decide the evidence for each LO (Sections 1, 2.3)

1. For each LO, state the performance that would show it, taken from its verb, condition, and criterion.
2. Choose traditional or authentic evidence from the LO's tags (2.3).
3. Group LOs that one summative assessment can cover; keep each Integration LO whole.

### Step 3. Choose the summative assessments (Sections 3.2, 3.3)

1. Pick a format for each group by level, course level, and class size.
2. For a timed test, apply the length rule and the 10 to 20% guideline.
3. For an authentic assessment, list the smaller assignments that build to the final product.

### Step 4. Add formative assessments and draft the entries (Sections 2.2, 3.1, 3.3)

1. Before each summative assessment, add at least one formative, low-stakes entry per LO.
2. Turn each prior-knowledge Check into an entry at the start of the term or unit; use each named wrong idea as a concept-test distractor.
3. Set the timing with the rules in 3.3.
4. Write each entry with the template in 2.2.
5. Draft as many entries as the calling instructions request.

### Step 5. Validate against the quality checklist

Test every entry. Rewrite and retest any failure.

| Test | Pass condition |
|---|---|
| Aligned | Covers named LOs. Requires the stated performance at the tagged level. Assesses only what will have been taught and practiced by then. |
| Actionable | Names the decision or change its results inform, early enough to act. A summative entry names what it certifies and, during the term, how students use the returned work. |
| Feasible | Fits the class size and the time available to take, grade, and return it. A timed test passes the length rule. |
| Transparent | A summative entry states how students learn beforehand what is expected. |

Then check the set for balance: every LO has formative and summative entries; low-stakes entries outnumber high-stakes ones; each LO is assessed more than once, with time between; later tests are cumulative; every prior-knowledge Check is scheduled. Return the plan to the user for approval.

### Worked example A: Introductory biology

- **Step 1.** Context (cell biology; class size 200; 10 weeks), LOs 1-4, and prior-knowledge items 1-2 from the two earlier guides.
- **Step 2.** All four LOs call for traditional evidence; LO 4 (`Analyze`) needs unfamiliar experiments.
- **Step 3.** With 200 students: a midterm and a cumulative final, mostly multiple-choice with a few short-answer questions. LO 4 questions form the 10 to 20% high-level share.
- **Step 4.** Entries:
  1. "Week 1 diagnostic. Type: formative; low-stakes; traditional. Technique: diagnostic assessment from prior-knowledge item 1. Timing: week 1; scanned that week. Covers: graphing for LO 3. Use: decides on a graphing review."
  2. "Concept tests. Type: formative; low-stakes; traditional. Technique: two concept tests a week; the first is the Check from item 2, with 'the lungs' as a distractor. Timing: weeks 2-9; results at once. Covers: LOs 1 and 2. Use: a split vote leads to pair discussion and a second vote."
  3. "Problem sets. Type: formative; low-stakes; traditional. Technique: weekly problem-solving assignment with one earlier topic; a random part is graded. Timing: weekly; returned within a week. Covers: LOs 3 and 4. Use: the most common error is reworked in class."
  4. "Midterm. Type: summative; high-stakes; traditional. Technique: multiple-choice and short-answer test. Timing: week 5; returned next class with an exam wrapper. Covers: LOs 1-3. Use: certifies LOs 1-3; wrapper responses return in week 10. Expectations: study guide in week 4."
  5. "Final exam. Type: summative; high-stakes; traditional. Technique: cumulative multiple-choice and short-answer test. Timing: exam week; graded that week. Covers: LOs 1-4. Use: certifies all four LOs. Expectations: study guide in week 10."
- **Step 5.** The first draft "Final exam worth most of the grade" failed Actionable and Transparent; entries 4 and 5 replaced it. The set is balanced: every LO has both kinds of entry, the final is cumulative, and both prior-knowledge Checks are scheduled.

### Worked example B: Senior capstone design

- **Step 1.** Context (engineering capstone design; class size 40; two 10-week terms), LOs 1-5, and prior-knowledge items 1-2 from the two earlier guides.
- **Step 2.** The LOs run from Analyze to Create and include an Integration LO, so the evidence is authentic.
- **Step 3.** One summative portfolio built from milestones. No timed tests, so the 10 to 20% guideline does not apply.
- **Step 4.** Entries:
  1. "Week 1 diagnostic. Type: formative; low-stakes; traditional. Technique: diagnostic assessment from prior-knowledge items 1 and 2. Timing: term 1, week 1; marked per student that week. Covers: core analysis and measurement scatter for LOs 3 and 4. Use: decides which methods to prompt for and whether to review scatter."
  2. "Project prospectus. Type: formative; low-stakes; authentic. Technique: Paper or Project Prospectus. Timing: term 1, week 2; comments within a week. Covers: LO 1. Use: teams revise requirements before milestone 1."
  3. "Concept grid. Type: formative; low-stakes; authentic. Technique: Pro and Con Grid on three concepts. Timing: term 1, week 5; discussed that day. Covers: LO 2. Use: teams repair weak criteria before milestone 2."
  4. "Test memo. Type: formative; low-stakes; authentic. Technique: Analytic Memo on the first prototype test. Timing: term 2, week 4; comments within a week. Covers: LOs 3 and 4. Use: teams change the design or the test plan."
  5. "Team check. Type: formative; low-stakes; authentic. Technique: Group-Work Evaluation. Timing: each milestone; read before the next team meeting. Covers: LO 5. Use: each team agrees on one process change."
  6. "Design portfolio. Type: summative; high-stakes; authentic. Technique: reports and a presentation built from milestones: requirements document, concept-selection report, final report with prototype demonstration, each with a self-assessment. Timing: term 1, weeks 4 and 8; end of term 2; comments within a week. Covers: LOs 1-5. Use: certifies LOs 1-5; milestone comments redirect the next stage. Expectations: criteria and dates shared in week 1."
- **Step 5.** The first draft "Final report and presentation" failed Aligned: it left LOs 1, 2, and 5 without evidence. Entry 6 replaced it. The set is balanced: every LO has both kinds of entry, each is assessed at more than one milestone, and both prior-knowledge Checks are scheduled.

## Appendix: Quick-Reference Cheat Sheet

**1. Inputs**

- ☐ Course context, approved LOs with tags, and confirmed prior-knowledge items present; otherwise stop and ask.

**2. Evidence**

- ☐ Each LO has a stated performance as evidence.
- ☐ Traditional or authentic evidence chosen from the LO's tags.
- ☐ LOs grouped for summative assessment; Integration LOs kept whole.

**3. Summative**

- ☐ Format fits level, course level, and class size.
- ☐ Timed tests: instructor's time under one-third of students'; 10 to 20% high-level.
- ☐ Authentic assessments built from scaffolded assignments.

**4. Formative and timing**

- ☐ At least one formative, low-stakes entry per LO before its summative assessment.
- ☐ Every prior-knowledge Check scheduled; wrong ideas used as concept-test distractors.
- ☐ Spacing, retrieval practice, and interleaving applied; exam wrappers attached.
- ☐ Each entry written with the template in 2.2.

**5. Validate**

- ☐ Aligned: named LOs, tagged level, only what was taught and practiced.
- ☐ Actionable: names the decision or change; early enough to act.
- ☐ Feasible: fits class size and time; timed tests pass the length rule.
- ☐ Transparent: summative entries state how students learn the expectations.
- ☐ Set check: formative and summative for every LO; more low-stakes than high-stakes; spaced and cumulative; Checks scheduled.
- ☐ Plan returned to the user for approval.

## References

1. Lovett, M. C., Bridges, M. W., DiPietro, M., Ambrose, S. A., & Norman, M. K. (2023). *How learning works: 8 research-based principles for smart teaching* (2nd ed.). Jossey-Bass. Appendix D, "What Are Concept Maps and How Can We Use Them?" (pp. 229-231); Appendix J, "What Are Exam Wrappers and How Can We Use Them?" (pp. 252-254).
2. Felder, R. M., & Brent, R. (2016). *Teaching and learning STEM: A practical guide*. John Wiley & Sons. Chapter 8, "Evaluating Knowledge, Skills, and Understanding," sections 8.0-8.3 (pp. 155-174).
3. University of Washington, Teaching@UW. (n.d.). *Creating assessments*. https://teaching.washington.edu/course-design/assessment/creating-assessments/ (accessed December 20, 2026).
4. University of Connecticut, Center for Excellence in Teaching and Learning (CETL). (n.d.). *50 classroom assessment techniques (CATS)*. https://cetl.uconn.edu/resources/teaching-and-learning-assessment/teaching-and-learning-assessment-overview/50-assessment-techniques/ (accessed December 20, 2026).
5. Cauley, K. M., & McMillan, J. H. (2010). Formative assessment techniques to support student motivation and achievement. *The Clearing House, 83*(1), 1-6. https://doi.org/10.1080/00098650903267784
6. Wiliam, D. (2011). What is assessment for learning? *Studies in Educational Evaluation, 37*(1), 3-14. https://doi.org/10.1016/j.stueduc.2011.03.001
7. Gonzalez, J. (2016, December 11). *6 powerful learning strategies you MUST share with students*. Cult of Pedagogy. https://www.cultofpedagogy.com/learning-strategies/ (accessed December 20, 2026). Used: spaced practice, retrieval practice, interleaving, and the closing advice as it applies to those three.
8. Angelo & Cross. (1993). *Classroom assessment techniques*. Jossey-Bass. Not consulted directly; reference 4 credits its list to these authors.

**Source map**

- Section 1: 1.1 follows references 2 (section 8.0), 3, 5, and 6. 1.2 follows references 5 and 6; its scenario adapts an example in reference 6. 1.3 follows reference 2 (sections 8.2 and 8.3.2) and the Aligned test of [[Learning_Objectives_guide.md]]; its scenario reports a study described in reference 2. 1.4 follows references 2 (section 8.3.2), 3, 5, and 6. 1.5 follows references 2, 3, 6, and 7. 1.6 follows references 2 (section 8.3.4) and 6. The scenarios in 1.1, 1.4, and 1.5 are original illustrations. Most guidance on feedback in references 5 and 6 is left for [[Rubrics_n_Feedback_guide.md]].
- Section 2: the assessment-plan entry and its six elements (2.1, 2.2) are a synthesis of references 2, 3, 5, and 6. The meanings in 2.3 follow reference 3; the "LO tags it suits" column is synthesis that combines reference 3's contrast of traditional and authentic assessment, reference 2's statement that multiple-choice questions can reach every level except Create, and the tags of [[Learning_Objectives_guide.md]]. The entries in 2.4 are original; the length rule cited there comes from reference 2.
- Section 3: the descriptions in 3.1 paraphrase reference 4, which gives one line per technique (Groups I, II, III, IV, V, and X); concept-map detail comes from reference 1, Appendix D, and the exam wrapper from reference 1, Appendix J, and reference 2 (section 8.3.3). The "Checks" column restates the group headings of reference 4, except in the last two rows, which restate the techniques' own descriptions. All samples are original. 3.2 follows reference 2, sections 8.1-8.3, including every number in it; the row on reports and presentations draws on reference 3, and colored cards as a way to vote in a concept test come from [[Rubrics_n_Feedback_guide.md]] 3.1. In 3.3, spacing, retrieval practice, and interleaving follow reference 7; the testing-frequency finding is reported in reference 6; weekly assignments, cumulative exams, and study guides follow reference 2; exam-wrapper timing follows reference 1, Appendix J. The rules by course level and class size are synthesis: decision rules built on properties the sources state, with no thresholds from the sources. Applying the 10 to 20% guideline to timed tests only is a synthesis that reconciles reference 2 with the levels in [[Learning_Objectives_guide.md]].
- Section 4 and the Appendix: a synthesis of Sections 1-3 and of the inputs defined in [[Learning_Objectives_guide.md]] and [[Prior_Knowledge_guide.md]]. The four tests and the balance check are original to this guide; "actionable" reflects the definition of formative assessment in references 5 and 6. Both worked examples are original and continue those in the two earlier guides.
