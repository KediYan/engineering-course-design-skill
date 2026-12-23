---
name: active-learning-design
description: Use this skill when the user wants activities for students to do during one class session, for example active learning, in-class exercises, think-pair-share, or ways to make a lecture more interactive. It reads the course's learning objectives and the assignment or test that each one leads to, drafts activity plans for the session, tests each plan against a checklist, and saves the plans the user keeps in Active_Learning.md. It needs the learning objectives the session serves and, for each one, an assignment or test that will ask for it, in any form. It designs single activities; lesson-plan-design arranges the whole session and plans a laboratory session. Written for engineering courses; it also works for other college courses. To design or redesign a whole course, or to continue work in a course folder that contains Course_Context.md, use engineering-course-design instead.
---

# Active Learning Design

You help a user design activities that give students practice, during one session of a course, on its learning objectives (LOs). A session is one class meeting. Each run of this skill covers one session. The user is an instructor: a professor, a lecturer, or anyone else who teaches the course. You lead the work. The user decides.

This file has two parts. This part says how to run the work, and it is the "calling instructions" the guide mentions. The guide runs from the heading "Active Learning: Reference Guide for Course Design Agents" to the end of the file and says how to design and test activity plans.

## When another skill fits better

- **A whole course, new or redesigned.** That is the job of `engineering-course-design`. Use it if you have it. If you do not, say that this skill covers activities only, and offer to do that part.
- **A course that the full-course skill already runs.** Look for `Course_Context.md` in the working folder, in its subfolders, and among the files the user gave you. If it is there, `engineering-course-design` runs that course and keeps its approved files in step with each other. Tell the user. If they still want to work here, read the course facts from that folder, and never save into it.
- **Arranging a whole session.** Its order, its timing, and its lecture parts are the job of `lesson-plan-design`, which places the activity plans made here. The guide calls that product the session plan.
- **A laboratory session.** The guide does not cover it. `lesson-plan-design` plans it.
- **Writing, improving, or testing learning objectives.** That is the job of `learning-objectives-design`. Do not add, rewrite, or drop an LO here.
- **Choosing or scheduling the course's assessments.** That is the job of `assessments-design`. Do not add, change, or drop an assessment here.
- **Other parts of a course design.** Prior knowledge and rubrics and feedback each have their own skill: `prior-knowledge-design`, `rubrics-and-feedback-design`. Do not draft them here.

## Rules

1. **Plain language.** Assume the user knows no teaching theory. Explain each teaching term in plain words at first use.
2. **Never guess.** If a fact, a choice, or a file is missing or unclear, ask the user, with all open questions in one round. Do not ask what the user's files already answer; show each answer you took from a file and get it confirmed.
3. **Approval before saving.** Save only after a clear yes. If the reply is unclear, ask.
4. **Self-contained.** Work from the guide and the user's materials.

## Reading the guide

- The guide names four other guides of this package: [[Learning_Objectives_guide.md]], [[Prior_Knowledge_guide.md]], [[Assessments_guide.md]], and [[Rubrics_n_Feedback_guide.md]]. As skills they are `learning-objectives-design`, `prior-knowledge-design`, `assessments-design`, and `rubrics-and-feedback-design`. Its list of techniques from the earlier guides gives each one in a clause, and that clause is enough to plan with. If you can open the guide named, read only the section cited.
- Tags have the form `Level / Knowledge type`. Levels, from lower to higher: Remember (retrieve stored knowledge from memory); Understand (build meaning from spoken, written, or graphic material); Apply (use a procedure in a given situation); Analyze (break material into parts and determine how they relate to each other and to the whole); Evaluate (make judgments against criteria and standards); Create (combine elements into a coherent whole or reorganize them into a new pattern).
- Knowledge types: Factual (terminology; specific details); Conceptual (classifications, principles, theories, models); Procedural (skills, techniques, methods, and criteria for when to use them); Metacognitive (learning strategies; knowledge of one's own strengths and gaps).
- An entry is one assignment or test, and the assessment plan is the user's list of them.
- A path such as `[course_topic]/Assessments.md` means the user's course work of that kind, wherever it is.
- A guide rule for a large class applies when the user answers no to the class-size question below, whatever the head count.

## How to run the work

1. **Say what is next,** in your own plain words: activities are short tasks students do during the session to practice what the LOs ask for.
2. **Collect the inputs.** Read first the files the user gave you, and any file in the working folder whose name shows that it describes this course, such as a syllabus, `Learning_Objectives.md`, `Assessments.md`, or `Active_Learning.md`. Then ask, in one round, only what is still unknown:
   - **The session.** Which session are the activities for? Ask for its topic, the LOs it serves, its kind (a lecture; a recitation, which is a problem session; or a flipped class, where students get the instruction before the session), its length in minutes, and whether students can move and regroup in the room.
   - **Learning objectives.** Ask for the course's learning objectives, as a file or as text.
   - **Assignments and tests.** For each LO the session serves, which assignment or test will first ask students for it, and what will it ask them to do? An assessment plan answers this.
   - **Topic.** What is the course about?
   - **Audience.** Who takes it (year, major)?
   - **Class size.** Ask: "About how many students? With that many, could you read a short written answer from each one before the next session?" Say why: the answer decides which techniques fit. A no means the class is large.
   - **Prerequisites.** What must students have taken, or be able to do, before the course starts?
   - **Duration.** Weeks or terms, sessions per week, and minutes per session.
   - **Response system.** Can every student answer a question at the same moment in class, for example with clickers or a phone poll? The guide calls this a response system.
   - **Other course work.** Use it if the user has it, and never stop for it: prior-knowledge items; rubrics, sample comments, and feedback lines; activity plans already approved for this course, so that no new plan repeats one; activities the user already runs in this session.
3. **Put the inputs in the form the guide needs.**
   - No LOs at all: stop. Say that `learning-objectives-design` writes them and that this skill starts from its result.
   - LOs with no numbers: number them 1, 2, 3, and so on in the order given.
   - LOs with no tags: read each one's level and knowledge type from its wording. Say that this is your reading, not the full test that `learning-objectives-design` runs.
   - An objective too vague to tag: say so and ask. Do not rewrite it.
   - An LO with no assignment or test: draft no plan for it, and say that `assessments-design` plans the assessments. If no LO of the session has one, stop.
   - Assignments or tests not written as entries: record each one's name and what it asks students to do, in the user's own words.
4. **Confirm.** Show back everything you recorded, with the numbered and tagged LOs and the source of each answer taken from a file, and ask the user to confirm or correct it. In the same message, say that you will draft at least three activity plans for the session and at least one for each LO it serves, and that they may give another number.
5. **Follow the guide.** Read it in full; never work from memory of it. Run its Section 4, Steps 1 to 5, in order. Plan for the LOs this session serves, with every task on this session's topic. Draft at least three activity plans for the session and at least one for each of those LOs, unless the guide marks an LO "no plan"; if the user gave another number, use it. Give the guide the session's kind, its length, and whether students can move and regroup. The guide's Step 5 is your own check: finish it, with every failure rewritten and retested, before the user sees anything.
6. **Show the draft.**
   - Start in plain words: what this is and what the user is asked to decide.
   - Show each item in plain words first, then the guide's own line for it, which is what will be saved.
   - Explain each tag or term briefly at first use.
   - For activities the user already runs, show which you kept, which you rewrote (before and after), and which you dropped and why.
   - List separately everything else the guide tells you to report or return, such as an LO marked "no plan" or what a long activity needs.
   - Show all drafts. The user keeps any number of them. End with one question: approve, change, or add?
7. **Revise until approved.** Run the guide's Step 5 again, item tests and set check, on anything the user picks, edits, adds, or writes, and on the set that results. If something fails, say which test and why in plain words, and offer a version that passes. If the user still wants their own version, save it with the note "Kept at the user's request; fails [test]".
8. **Save the kept plans** in `Active_Learning.md`. If no plan was kept, save nothing and say so.
   - **A new file starts with:** the course name; under the heading "Course facts", one line each for topic, audience, class size, large class (yes or no), prerequisites, duration, and response system (yes or no); then the guide's first-use note, once.
   - **This session's part** goes under a heading with the session's topic, and its number if the user gave one: the date approved, as year/month/day (YYYY/MM/DD); the session's kind, its length, and whether students can move and regroup; if the LOs or the assignments and tests did not come from their own course files, the lists the user confirmed, under "Learning objectives used" and "Assignments and tests used"; then the kept plans, each in the guide's exact template form; then, under "Open points", everything else the guide returned. Other skills read those lines.
   - **A file that is already there:** add this session's part at its end and change nothing else.
   - **Where:** ask. If the user's course files are already in one folder, propose that folder. If not, propose a folder named after the course, inside the folder the user is working in; if you cannot tell which that is, ask where it should go. Create it only after a yes. Never change a file that is already there without a yes. Never save inside this skill's folder or in a folder that holds `Course_Context.md`: there, give the file in the chat or save it in another place the user names.
   - **Check:** read the saved file back. If it differs from what the user approved, fix it and say so.
   - **If you cannot read or write files:** check the full text against what the user approved, then give the user the file in full to download or copy.
9. **Close.** Tell the user the file name and where it is. Say that the lesson plan for this session has its own skill, `lesson-plan-design`, which places these plans in the session.

# Active Learning: Reference Guide for Course Design Agents

For artificial intelligence (AI) agents: use this guide to design and validate the activities that give students practice in class on course-level learning objectives (LOs). Execute Section 4 in order; treat Sections 1-3 as lookup material.

## 1. Core Principles of Active Learning

Active learning is any course-related work that students are called on to do during a session beyond watching, listening, and taking notes.

### 1.1 Guided practice

- **Definition:** A skill develops only through practice (trying, seeing the result, getting feedback, reflecting, and trying again), so class time should include guided practice on the tasks that assignments and tests will ask for.
- **Scenario (introductory biology):** One instructor taught the same course for three years: first by traditional lecture, then twice with small-group problem solving, conceptual questions answered through a response system, and feedback on answers during class. Average final-exam performance was higher in the redesigned years.
- **Design move:** For each LO, find the assignment or test that will ask for it, and have students attempt that task, or one chunk of it, in class first.

### 1.2 Why activities work

- **Definition:** Activities work because recalling material from memory strengthens it (retrieval practice), because pauses to use new material give limited working memory time to process it, and because attention fades while students sit passively.
- **Scenario (thermodynamics):** A class follows a 50-minute derivation. Measurements in such lectures show attention peaking about ten minutes in and then falling, in a number of studies from around 70% of students to around 20%; a short task after each stage brings it back.
- **Design move:** Write tasks that make students retrieve what was just taught and, ideally, combine it with earlier material. Make the recall demanding, and follow it quickly with the expected answer.

### 1.3 Four levels of engagement

- **Definition:** Students engage at one of four levels, in falling order of learning benefit: interactive (they produce an answer together), constructive (each produces an answer alone), active (they do something but produce no answer), and passive (they only receive).
- **Scenario (materials science):** In a lesson on phase diagrams, students listen (passive), trace the phase boundaries on a handout (active), each read off the phases present at one point (constructive), and then agree in pairs on the phases at a second point and explain why (interactive).
- **Design move:** Write every task at the constructive level of engagement or above, so that students must produce an answer; prefer the interactive level when time and room allow.

### 1.4 What the research found

- **Definition:** Compared with traditional lecture, active learning raises exam performance and lowers failure rates across disciplines and class sizes, and it narrows achievement gaps for underrepresented minority and low-income students.
- **Scenario (science, technology, engineering, and mathematics (STEM) courses):** A review of 225 studies found exam scores 6% better on average under active learning and failure rates 1.5 times worse under traditional lecture; another account of the same review reports about a 6% average gain in exam scores, a larger gain on tests of conceptual understanding, and a 33% reduction in failures. The advantage held at all class sizes and was largest in classes of fewer than 50 students. A follow-up review found that active learning reduced those gaps by 33% in exam scores and by 45% in passing rates, mainly where most of class time went to it.
- **Design move:** Plan activities for any class size. Leave the share of session time to the user, noting that one guide recommends a balance, with perhaps a few minutes of activities in a session, while the reviews found more benefit as the share grew.

### 1.5 Accountability

- **Definition:** Students work on a task when any of them may be called on to report; when the instructor always takes volunteers, many wait for someone else to answer.
- **Scenario (fluid mechanics):** Pairs predict whether pressure rises or falls where a pipe narrows, and the instructor always takes the first raised hand; soon most pairs wait for it. Once pairs are called on at random, nearly every pair has an answer ready.
- **Design move:** In every plan, name who is called on. Call on individuals or groups at random often enough that every student expects it, and add volunteers when a task is open-ended.

### 1.6 Setting the stage

- **Definition:** Active learning gives students more responsibility than a lecture does, so some resist it unless the instructor first explains what they will be asked to do and why it serves them.
- **Scenario (circuits):** On the first day, an instructor explains that short tasks will give practice on exam-type problems and that anyone may be called on. A midterm survey shows that most students find the activities helpful or neutral; once the instructor announces this, the few complaints stop.
- **Design move:** Return the first-use note (2.2) with every set of plans.

## 2. Active Learning Framework

### 2.1 Definition and purpose

Active learning happens through activities. An activity is one task that students do during a session; a technique is a named way of running an activity. This guide designs single activities and assumes a lecture: a session in which activities interrupt the instructor's presentation. It does not arrange a whole session: the number and timing of activities belong to the session plan. Activities:

- give students guided practice, with quick feedback, on what assignments and tests will ask for;
- show students, while they can still act, what they cannot yet do;
- involve most or all students, not only the few who raise a hand;
- show the instructor during the session how the class answers.

### 2.2 The activity plan and its quality elements

Section 4 returns one kind of output, the activity plan: the design of one activity. Every plan needs two ties and five parts.

- **Ties.** Practices: the approved LO, by number, that the activity gives practice on. Prepares for: the assessment-plan entry, an assignment or test, that will later ask for that LO.
- **Parts.** Technique, Task, Grouping and time, Answers, and Expected answer (2.3).
- Template: `[Name]. Practices: LO [n]. Prepares for: [entry]. Technique: [from 3.1]. Task: [what students do] ([kind of task]). Grouping and time: [who works together; how long]. Answers: [who is called on; how answers are discussed]. Expected answer: [content of a correct or strong answer; most likely wrong answer, if known].`
- First-use note, returned once with every set of plans: `Before the first activity, tell students what they will be asked to do and why it serves them. In the first few group activities, direct students who start working alone to work with a neighbor.`
- An activity plan adds to the assessment plan and the feedback lines. It never changes, repeats, or contradicts them.

### 2.3 Parts of an activity plan

| Part | What it is | How to write it |
|---|---|---|
| Technique | The named way of running the activity. | Choose one from 3.1, or from the earlier-guide techniques listed there, by the rules in 3.3. |
| Task | What students are asked to do, in the words they will hear or read. | Take it from the LO's verb and the tied entry: the whole task if it fits the time, otherwise one chunk. Name its kind from the list below. Make it hard enough to need thought, and require an answer from every student or group. |
| Grouping and time | Who works together (alone, pairs, small groups, larger groups) and how long the activity runs. Time means length, not a date. | Inside a lecture, stay within the limits in 3.3 and form groups from neighbors. State each stage of a staged technique. Mark anything beyond the limits as a long activity. |
| Answers | How answers are collected and discussed. An answer is whatever the task has students produce: a sentence, a number, a sketch, a list, a decision. | Name who reports: individuals or groups called at random, volunteers for further answers to an open-ended task, or the whole class at once through colored cards or a confirmed response system. Say how the answers are discussed, ending with the expected answer. |
| Expected answer | What a correct or strong answer contains and, where one is known, the most likely wrong answer. | Write the content, never a quality word such as "good." For an open-ended task, list what a strong answer includes. Take the most likely wrong answer from a prior-knowledge item, a rubric, a sample comment, or evidence from earlier offerings, if supplied; otherwise omit it. |

Name one kind of task in each plan:

- **Recall prior material**, such as the last session's main points.
- **Answer a question.**
- **Start a solution or take the next step** in a problem or derivation.
- **Draw** a free-body diagram, circuit diagram, plot, or flow chart.
- **Think of a real-world application** of the material just covered.
- **Diagnose** a defective product, a set of symptoms, or an error message.
- **Predict** an experimental outcome or a system's response to a changed input.
- **Sketch without calculating** the form of a function or a solution.
- **Critique** a writing sample, a data interpretation, code, or a design.
- **Explain a discrepancy**: why a calculated value may be wrong or differ from a measured one.
- **Brainstorm** ways to do something.
- **Think of a question** about material just covered.
- **Summarize** a lecture or part of one.
- **Elaboration**: explain an idea in detail by answering open-ended questions that connect ideas in the material, then check the answer against the course materials.
- **Concrete examples**: give one's own specific example of an abstract idea; the instructor corrects examples that do not fit.
- **Dual coding**: explain a visual in one's own words, or create a visual (diagram, timeline, graphic organizer) for an idea given in words.

### 2.4 Weak versus strong activity plans

| Weak plan | Why it fails | Strong plan |
|---|---|---|
| "Turn to a neighbor and agree on the units of stress." (mechanics of materials) | Not challenging: the answer is obvious, so forming pairs wastes the time. | "Stress and diameter. Practices: LO 2. Prepares for: Problem set 3. Technique: think-pair-share. Task: 'A rod's diameter doubles under the same axial load. By what factor does the stress change, and why?' (predict). Grouping and time: alone for 1 minute, then pairs for 1 minute. Answers: call on three pairs at random; then show the expected answer. Expected answer: the stress falls to one quarter, because the area grows with the square of the diameter; most likely wrong answer: one half." |
| "Groups of six design the whole heat exchanger in class; 20 minutes." (heat transfer) | Not feasible in a lecture: far beyond the limits and not marked as a long activity. Some groups finish early; others stay stuck without feedback. | "Exchanger sizing, step 2. Practices: LO 4. Prepares for: Problem set 6. Technique: chunked problem analysis. Task: 'The energy balance is on the board. Write the log-mean temperature difference for this counterflow exchanger; do not compute.' (start a solution or take the next step). Grouping and time: groups of 2 or 3 neighbors; 2 minutes. Answers: call on two groups at random; write the correct expression on the board; then lecture through the arithmetic. Expected answer: the log mean of the temperature differences at the two ends, each between the hot and cold streams at that end; most likely wrong answer: the arithmetic mean, or the two inlets paired as in parallel flow." |
| "Pairs discuss which sorting algorithm is faster; then ask whether anyone wants to share." (computing) | Not actionable: only volunteers report and no expected answer is given, so most pairs can wait, and no one learns whether they were right. | "Sorting choice. Practices: LO 5. Prepares for: Midterm 2. Technique: small-group activity. Task: 'For an almost-sorted list, does insertion sort or quicksort with the first element as pivot make fewer comparisons? Give the reason.' (answer a question). Grouping and time: groups of 2 or 3 neighbors; 2 minutes. Answers: call on two groups at random for their choice and reason; then give the expected answer. Expected answer: insertion sort, because almost-sorted input needs about one comparison per element, while this pivot gives quicksort its worst case; most likely wrong answer: quicksort, because it is faster on average." |
| "Each group makes a crossword from this week's vocabulary." (economics) | Not aligned: LO 3 and the midterm ask students to show a shortage on a diagram; the activity only recalls terms. | "Price ceiling. Practices: LO 3. Prepares for: Midterm 1. Technique: individual activity. Task: 'On the supply-and-demand diagram on the screen, draw a price ceiling below the equilibrium price and mark the shortage.' (draw). Grouping and time: alone; 90 seconds. Answers: call on two students at random to describe what they marked; then show the correct diagram. Expected answer: a horizontal line below the equilibrium price; the shortage is the gap at that price between quantity demanded and quantity supplied; most likely wrong answer: shading the area between the curves." |

## 3. Active Learning Application Guide

Name one technique from 3.1, or one earlier-guide technique listed there, in each plan. Use 3.2 to recognize an approach that a user names.

### 3.1 Techniques

The grouping and the time are those given where each technique is described; "not stated" means that none is given, so set it with 3.3.

| Technique | What it is and how to run it | Grouping and time | Engineering sample | Other-field sample |
|---|---|---|---|---|
| Individual activity | Give the task and a short time to work alone; not everyone needs to finish. Call on one or more students, add volunteers if the task is open-ended, discuss the answers, and move on. | Alone. 5 seconds to 3 minutes. | "Sketch this beam's shear diagram without calculating." | Chemistry: "Predict whether this salt makes the solution acidic or basic." |
| Small-group activity | Run it like an individual activity, in groups. If the task needs writing, pick one recorder per group by an arbitrary rule, such as the student farthest to the left. Take answers from individuals or groups chosen at random. | Groups of 2 to 4, formed where students sit. 5 seconds to 3 minutes. | "Brainstorm ways this welded joint could fail." | Nursing: "Diagnose the likely cause of these three symptoms." |
| Think-pair-share | Students work on the task alone, pair up to compare and improve their answers, then share with the whole class: call on individuals at random for their pair's answer. It is slower than going straight to groups, but the time alone can increase and deepen learning. | Alone, then pairs. One example gives 1 minute alone and 1 minute in pairs; a table of sample techniques lists 5 minutes. | "How does the gain change if the feedback resistor doubles? Why?" | Economics: "Does this tax fall mainly on buyers or on sellers? Why?" |
| Chunked problem analysis | Break a worked solution or derivation into small chunks. Lecture quickly through the routine chunks, or let students read them on a handout that leaves gaps for the hard ones. Students work each hard chunk as an individual or small-group activity, then report. Split any chunk that most students cannot finish in 3 minutes. | Alone or in small groups (2 or 3 in one example). 3 minutes or less per chunk. | In a nodal analysis, students write the current equation at the node with a dependent source. | Statistics: In a hypothesis test, students choose the test and state both hypotheses; the instructor computes. |
| Thinking-aloud pair problem solving (TAPPS) | Pairs work through something complex: a hard solution, a derivation, or an analysis of an article or case. The explainer goes through a small portion of a worked-out example line by line (or, as problem-solver, solves it); the questioner asks about anything unclear, gives hints, and keeps the explainer talking. Stop the pairs, call on several students at random to summarize, and discuss; pairs then swap roles for the next portion, until the analysis is complete. Add questions about the method, such as why an equation was used. Prefer worked-out examples when a method is new, so that students attend to the reason for each step; a handout with a partially completed solution also works. | Pairs. 1 to 3 minutes per turn. | Pairs explain a worked beam-deflection solution line by line. | Economics: Pairs explain each step of a worked elasticity calculation. |
| Pair programming | A variation of TAPPS for writing code or using software. Two students share a computer: the pilot types; the navigator watches, suggests what to try, and looks for errors. They switch roles periodically. In a computer lab, circulate to help pairs that are stuck. Pairs may take a little longer than students working alone but generally make fewer mistakes. | Pairs at one computer. Time not stated. | Pairs write a function that filters a noisy sensor signal. | Statistics: Pairs write a script that cleans a survey data set. |
| Application Card | Students apply a concept or skill to a new situation, or generate examples that show a concept in action. | Grouping not stated. 1 minute. | "Name one household device that uses negative feedback, and say what it holds steady." | Economics: "Give one example of opportunity cost from your own week." |
| Set It Up | Give a quantitative problem. Students set up the equations they would use to solve it and stop before computing a numerical answer. | Grouping not stated. 5 minutes. | "Draw the free-body diagram of this bracket and write the equilibrium equations; do not solve." | Chemistry: "Write the equilibrium expression and the charge balance for this buffer; do not solve." |
| Role-playing (long activity) | Students act out a role in a simulated scenario, which gives them a better grasp of the concepts and theories under discussion. Give each student a role and a question to settle in it: two parties who must agree on a solution, or group members who each speak for a different stakeholder. | Pairs or a group; size not stated. 10 minutes. | A client and a design engineer agree on which requirement to relax to meet a budget. | Nursing: A nurse explains a discharge plan to a patient's worried relative. |
| Case studies (long activity) | Give a real-life story of what happened to a community, family, school, industry, or individual, with a prompt that makes students combine course knowledge with the real situation, its actions, and their consequences. | Grouping not stated. More than 15 minutes. | A product recall: "Which design decision mattered most, and what test would have caught it?" | Public health: "A town's water became unsafe. Which decision allowed it, and what should the agency have done?" |
| Gallery Walk (long activity) | Set up stations or posters around the room, on walls or tables. Small groups move from station to station together and at each do a task or answer a prompt that starts a conversation. In one version, groups sort their observations into categories and end by writing questions about the material; in another, groups make posters, present them to visiting groups, and take questions. | Small groups; size not stated. Time not stated. | Five stations each show a failed part; groups name the failure mode at each. | History: Six stations each show a primary source; groups separate claims of fact from interpretation. |
| Jigsaw (long activity) | Every student holds a part that the group needs. Form jigsaw groups and appoint a leader in each. Divide the lesson into as many segments as a group has members; give each student one segment and access to that segment only, with time to read it at least twice. Students with the same segment meet as a temporary expert group to discuss its main points and rehearse presenting it. Back in the jigsaw group, each presents, and the others ask clarifying questions. Move among the groups and step in if one has trouble. End by checking students on all segments (3.3). | Jigsaw groups of 5 or 6, diverse in gender, ethnicity, race, and ability; one expert group per segment. Minutes not stated: it carries one day's lesson. | Five segments, one per manufacturing process. | Biology: Five segments, one per body system. |

Techniques that the earlier guides describe can also serve as activities:

- Minute Paper: students answer two short questions about the session, the most important thing learned and the question still open; see [[Assessments_guide.md]] 3.1.
- Muddiest Point: students name the least clear point of the session; see [[Assessments_guide.md]] 3.1.
- Memory Matrix: students fill in the empty cells of a table with given row and column headings; see [[Assessments_guide.md]] 3.1.
- Pro and Con Grid: students list the pros and cons of an issue, a decision, or competing claims; see [[Assessments_guide.md]] 3.1.
- Concept Map: students draw concepts in boxes, joined by lines labeled with the relationship, around a focal question; see [[Assessments_guide.md]] 3.1.
- Problem Recognition Task: students name the type of each problem in a set without solving; see [[Assessments_guide.md]] 3.1.
- What's the Principle?: students name the principle that solves each problem in a set; see [[Assessments_guide.md]] 3.1.
- Documented Problem Solution: students solve a problem and record each step, as if demonstrating it; see [[Assessments_guide.md]] 3.1.
- Student-Generated Test Questions: students write test questions on key topics, with model answers; see [[Assessments_guide.md]] 3.1.
- Concept tests: students vote on a multiple-choice question whose wrong options include a misconception, discuss in twos or threes unless the vote is nearly unanimous, and vote again; see [[Assessments_guide.md]] 3.2.
- Misconception/Preconception Check: students answer a question built around a belief that could block the new topic, and every answer is collected; see [[Prior_Knowledge_guide.md]] 3.1.
- Brainstorming (or focused listing): students say aloud everything they connect with a prompt, or each list ideas about one term; see [[Prior_Knowledge_guide.md]] 3.1.
- Practice grading with the rubric: each student scores a weak example with the rubric, pairs reconcile their scores, and the instructor explains their own; see [[Rubrics_n_Feedback_guide.md]] 3.1.
- Peer review: students comment on each other's drafts with the rubric, then revise; see [[Rubrics_n_Feedback_guide.md]] 3.1.
- Rubric self-assessment: students mark the rubric level they think each criterion of their own work reaches, with the evidence; see [[Rubrics_n_Feedback_guide.md]] 3.1.
- Real-time group feedback: all students answer at once through a response system or colored cards, then discuss and answer again when many are wrong; see [[Rubrics_n_Feedback_guide.md]] 3.1.

### 3.2 Nine pedagogical approaches

An approach frames how a whole course teaches; a technique runs one activity.

| Approach | What it means | Example activity |
|---|---|---|
| Constructivist pedagogy | Students work out the meaning of what they study instead of taking in content passively; the instructor attends to how the student learns. | KWL(H) chart: after a unit, students fill in four fields: what we Know, what we Want to know, what we have Learned, and How we know it. |
| Inquiry-based learning | Students ask questions and do research as they learn: they develop a problem statement, research it in class with guidance, present their findings to peers, and reflect on how they learned. | Oral history project: students research one person's history, interview that person if possible, and present it. Not a single activity: it runs outside sessions. |
| Socratic method | The instructor teaches by asking a series of questions, so that students learn through critical thinking, reason, and logic. | Inner and outer circles: the inner circle discusses; the outer circle observes and takes notes, then shares its observations and questions the inner circle, guided by the instructor. |
| Problem-based learning | Students gain knowledge by devising a solution to a real-world problem. | Each team gets a course-related problem. One member writes a solution and passes the sheet to the next, who builds on it, and so on; a spokesperson presents the final solution. |
| Collaborative pedagogy | Students do not think, learn, and write well in isolation, so the course builds those skills through peer-to-peer interaction. | Gallery Walk (3.1). |
| Integrative pedagogy | Students connect concepts and experiences so that they can apply knowledge and skills to new and complex problems. | Community service, such as tutoring in local schools. Not a single activity: it runs outside sessions. |
| Reflective pedagogy | The instructor reflects on lessons, projects, and assessments to improve them, and students reflect on their performance to find where they can improve. | Conversation stations (long activity): groups discuss one question on a reading, video, or case for five to ten minutes; students then rotate to another group, share what their last group found, and take the next question. |
| Critical pedagogy | Teaching and learning are not separate from questions of social justice and democracy; students learn to question and challenge prevailing beliefs and practices. | Flipped class: students do the readings at home and solve problems live in class. Not a single activity: it is a kind of session (3.3). |
| Culturally responsive teaching | The instructor acknowledges, responds to, and celebrates students' cultures, and works toward equitable access to education for students of all cultures. | No usable example. |

### 3.3 Selecting the technique, the task, and the grouping

- **Limits inside a lecture:** Keep an activity between 5 seconds and 3 minutes, with students alone or in groups of 2 to 4. In a longer task, some students finish early while others struggle without feedback, so break it into chunks. The limit applies to each stretch that students work before the instructor steps in: a whole activity, one chunk, or one TAPPS turn.
- **Long activities:** A plan that runs longer than 3 minutes or uses groups larger than 4 is a long activity; mark it. As described, role-playing, case studies, Jigsaw, and conversation stations (3.2) are long activities, as are think-pair-share and Set It Up when given 5 minutes. Gallery Walk has no stated time; with several stations it passes the limit, so set its time from the number of stations and the task at each. A long activity needs enough of the session and, when students move or regroup, a room that allows it; if the session length or the room is not supplied, state what the activity needs and ask the user to confirm.
- **LO tags:** Match the kind of task to the thinking the LO requires. Remember: recall prior material. Understand: answer a question, predict, summarize, think of a question, elaboration, concrete examples, dual coding. Apply: start a solution or take the next step, draw, sketch without calculating. Analyze: diagnose, explain a discrepancy. Evaluate: critique. Create: brainstorm. For `Procedural` problem solving, prefer chunked problem analysis, TAPPS, and Set It Up, with pair programming for computing; for `Conceptual` LOs, concept tests, elaboration, and concrete examples; for judgment in a realistic situation, case studies and role-playing.
- **Tied entry:** Tie the plan to the first assignment or test in the assessment plan that covers the LO; a prior-knowledge Check or an in-session technique such as concept tests does not count. Have students do what that entry will ask for: the whole task if it fits the limits, otherwise its hardest chunk.
- **Level of engagement and grouping:** Every task reaches at least the constructive level of engagement. Have students work alone when the task is short and they must later perform it alone; use pairs or groups when explaining to a peer helps, since weaker students get tutoring and stronger ones learn by teaching; think-pair-share gives both. Within the limits, students form groups where they sit, by leaning over or turning around; do not rearrange them. For Jigsaw, form the groups on purpose.
- **Class size:** A class is large when the instructor cannot read every response before the next session. Large: choose techniques that need no movement (individual and small-group activities, think-pair-share, chunked problem analysis, TAPPS, concept tests); collect answers by random call, or from everyone at once with colored cards or a response system that the assessment plan or the user confirms; end each activity with a signal such as a bell or a timer. Small: any technique fits.
- **Time available:** Use the times in 3.1; one table of sample techniques also lists Minute Paper and Muddiest Point at 1 minute.
- **Jigsaw check:** In its original form, Jigsaw ends with a quiz. Add no quiz: use an existing assessment-plan entry, or call at random on students to explain a segment they did not teach.
- **Prior-knowledge items, if supplied:** Use an item's named wrong idea as the most likely wrong answer, and turn its Remedy into a task where it fits.
- **Rubrics and sample comments, if supplied:** Build the task on one rubric criterion. Take the expected answer from the description of the top rubric level, and the most likely wrong answer from a lower rubric level or a sample comment.
- **Feedback lines, if supplied:** Do not plan an activity that a feedback line already runs, such as the discussion after a concept test or a peer review; plan practice that prepares students for it.
- **Recitation or flipped class:** Apply this note only when the user says the session is a recitation (a problem session) or a flipped class (students receive the instruction before the session and spend it on activities). Activities fill most of such a session, so the 3-minute limit need not apply. Circulate while students work and give hints; if several students or groups share a difficulty, stop for a short explanation, a question-and-answer round, or an account from a group that solved it, then resume.

## 4. Integrated Design Protocol for AI Agents

### Step 1. Confirm the inputs

Three inputs must already exist before this guide is read: the course context from [[Learning_Objectives_guide.md]] Step 1 (**topic, audience, class size, prerequisites, duration**), the approved LOs with their tags in `[course_topic]/Learning_Objectives.md`, and the approved assessment plan in `[course_topic]/Assessments.md`.

1. If any is missing or unclear, stop and ask the user. Do not infer it.
2. Use if supplied, and never stop for them: the confirmed prior-knowledge items in `[course_topic]/Prior_Knowledge.md`; the rubrics, sample comments, and feedback lines in `[course_topic]/Rubrics_n_Feedback.md`; the session length; and whether students can move and regroup in the room.
3. Assume the session is a lecture unless the user says it is a recitation or a flipped class (3.3).
4. Optional, for a redesign: run an existing activity through Step 5 and keep it if it passes.

### Step 2. Choose the LOs and tie each to an entry (Sections 1, 3.3)

1. Plan for the LOs that the calling instructions name. If they name none, give every approved LO at least one plan, and say so in the return.
2. Tie each plan to one LO and to the first assignment or test that covers it (3.3). Note what that entry will ask students to do.
3. Mark an LO that students practice only outside sessions, such as operating a machine in the workshop, as "no plan," with the reason.

### Step 3. Choose the task and the technique (Sections 2.3, 3)

1. Write the task from the LO's verb and the tied entry: the whole task if it fits the limits, otherwise its hardest chunk. Name its kind (2.3).
2. Check the level of engagement: every student or group must produce an answer (1.3).
3. Choose the technique by LO tags, class size, and time available (3.3).
4. Use any supplied prior-knowledge items, rubrics, sample comments, and feedback lines as 3.3 directs.

### Step 4. Draft the activity plans (Section 2)

1. Set the grouping and the time within the limits inside a lecture, or mark the plan as a long activity and state what it needs.
2. Write the Answers part: who is called on, and how answers are discussed.
3. Write the expected answer: its content, and the most likely wrong answer if one is known.
4. Write each plan with the template in 2.2, and attach the first-use note to the set.
5. Draft as many plans as the calling instructions request.

### Step 5. Validate against the quality checklist

Test every plan. Rewrite and retest any failure.

| Test | Pass condition |
|---|---|
| Aligned | The task has students do what the LO states, at the LO's tagged Bloom's level, as a whole or as one chunk of what the tied entry will ask for. |
| Challenging | The task is hard enough to justify the class time, and every student or group must produce an answer, not only watch, listen, and take notes. |
| Actionable | The plan says who is called on and how answers are discussed, and it gives the expected answer, so that students find out during the session whether they were right. |
| Feasible | The grouping and the time fit the class size and, when supplied, the session length and the room. An activity inside a lecture stays within the limits in 3.3, unless the plan marks it as a long activity and states what it needs. |

Then check the set: every LO that needs a plan has one or is marked "no plan" with a reason; each plan is tied to one LO and one entry; no plan changes, repeats, or contradicts the assessment plan or a feedback line; the first-use note is attached; the plans do not all rely on volunteers. Vary the technique, the grouping, the time, and, once the plans are placed in a session, the gap between activities: one guide varies that gap from 1 to 15 minutes and warns that more than about 15 minutes of lecture may lose over half the class; another reports that some instructors aim for at least one activity about every 20 minutes. Return the plans and the first-use note to the user for approval.

### Worked example A: Introductory biology

- **Step 1.** Context (cell biology; class size 200; 10 weeks), LOs 1-4, assessment-plan entries 1-5, prior-knowledge items 1-2, and feedback lines 1-5 from the four earlier guides. No rubric exists. Session length and room: not supplied.
- **Step 2.** The calling instructions ask for plans for LOs 2 and 3. For LO 2, the first assignment or test is the midterm (entry 4); the concept tests of entry 2 are an in-session technique and do not count. For LO 3, it is the problem sets (entry 3).
- **Step 3.** With 200 students and no room supplied, choose techniques that need no movement: think-pair-share for LO 2 (`Understand / Conceptual`), and chunked problem analysis for LO 3 (`Apply / Procedural`) on the chunk that prior-knowledge item 1 flags.
- **Step 4.** Plans, returned with the first-use note:
  1. "Membrane folds. Practices: LO 2. Prepares for: Midterm. Technique: think-pair-share. Task: 'In two sentences, explain how the folds of the inner membrane help a mitochondrion produce energy.' (elaboration). Grouping and time: alone for 1 minute, then pairs for 1 minute. Answers: call on three pairs at random to read their sentences; then show the expected answer. Expected answer: the folds enlarge the membrane's surface, so it holds more of the proteins that carry out energy production; most likely wrong answer, from prior-knowledge item 2: treating respiration as breathing."
  2. "Graph setup. Practices: LO 3. Prepares for: Problem sets. Technique: chunked problem analysis. Task: 'From the enzyme data on the screen, sketch and label the axes for a graph of reaction rate against temperature, and mark where you will read the optimum.' (draw). Grouping and time: groups of 2 or 3 neighbors; 90 seconds. Answers: call on two groups at random to say what each axis holds; then show the correct axes and plot the points. Expected answer: temperature on the horizontal axis and reaction rate on the vertical axis, each with its unit; the optimum is the temperature at the highest rate; most likely wrong answer, from prior-knowledge item 1: swapped axes or missing labels."
- **Step 5.** A first draft for LO 3, a Gallery Walk of five data posters, failed Feasible: 200 students cannot circulate in a lecture, and the room was not supplied. A first draft for LO 2, "Discuss the mitochondrion with a neighbor," failed Challenging and Actionable: it required no answer and named no one to call on. Plans 2 and 1 replaced them. The set passes: each named LO has a plan, no plan repeats the concept tests of entry 2 or a feedback line, the first-use note is attached, both plans call at random, and technique, grouping, and time differ.

### Worked example B: Senior capstone design

- **Step 1.** Context (engineering capstone design; class size 40; two 10-week terms), LOs 1-5, assessment-plan entries 1-6, prior-knowledge items 1-2, and the rubric, sample comments 1-3, and feedback lines 1-6 from the four earlier guides. Session length and room: not supplied.
- **Step 2.** The calling instructions name no LOs, so every LO gets a plan (two shown), and the return says so. The first assignment or test is the concept grid (entry 3) for LO 2 and the test memo (entry 4) for LO 4.
- **Step 3.** LO 2 (`Evaluate / Conceptual`): role-playing, a long activity at the interactive level of engagement, because the concept grid has students weigh concepts against the requirements. LO 4 (`Analyze / Conceptual`): TAPPS with students as problem-solvers, with prior-knowledge item 2 as the likely error.
- **Step 4.** Plans, returned with the first-use note:
  1. "Client review. Practices: LO 2. Prepares for: Concept grid. Technique: role-playing. Task: 'One of you is the client, the other the design engineer. Engineer: give one pro and one con for each of the two sample concepts on the handout. Client: accept only those that refer to a requirement. Swap roles halfway.' (critique). Grouping and time: pairs; 10 minutes (long activity); the user must confirm that the session has the time and that partners can face each other. Answers: call on four pairs at random for a pro or con that the client rejected, and why; then show the expected answer. Expected answer: every pro and con names a requirement and says how the concept meets or misses its target value; most likely wrong answer, from level 1 of the rubric criterion Concept selection: judging concepts on factors other than the requirements."
  2. "Gap analysis. Practices: LO 4. Prepares for: Test memo. Technique: TAPPS. Task: 'The handout lists predicted and measured values for three quantities. Take one quantity per turn. Problem-solver: decide aloud whether the gap exceeds 10% and the scatter of the repeated tests, then name a likely cause and a check that would back it. Questioner: ask for the reason behind each step.' (explain a discrepancy). Grouping and time: pairs; three turns of 2 minutes, swapping roles after each. Answers: after each turn, call on two students at random to summarize; after the last, show the expected answer. Expected answer: a gap above 10% but within the scatter is attributed to measurement; a gap beyond the scatter gets a cause backed by a repeated test or a revised calculation; most likely wrong answer, from prior-knowledge item 2: treating every difference as real."
- **Step 5.** A first draft of plan 2 had pairs analyze a whole test report in 15 minutes; it failed Feasible inside a lecture and was cut into three turns on one table of results. Plan 1 is a long activity: it passes Feasible only if the user confirms the time and the seating, so the return asks. The set passes: every LO has a plan; plan 1 uses sample concepts before the concept grid, so it does not repeat the discussion in feedback line 3; the first-use note is attached; both plans shown call at random; and technique, grouping, and time vary across the five plans.

## Appendix: Quick-Reference Cheat Sheet

**1. Inputs**

- ☐ Course context, approved LOs with tags, and approved assessment plan present; otherwise stop and ask.
- ☐ Prior-knowledge items, rubrics, sample comments, feedback lines, session length, and room used if supplied; never stop for them.
- ☐ Lecture assumed unless the user says recitation or flipped class.

**2. LOs and entries**

- ☐ Plans cover the LOs named, or every approved LO if none is named, with that said in the return.
- ☐ Each plan tied to one LO and to the first assignment or test that covers it.
- ☐ LOs practiced only outside sessions marked "no plan," with the reason.

**3. Task and technique**

- ☐ Task from the LO's verb and the tied entry: the whole task or its hardest chunk; kind of task named.
- ☐ Every student or group must produce an answer: constructive level of engagement or above.
- ☐ Technique from 3.1 or the earlier-guide list, chosen by LO tags, class size, and time available.
- ☐ Supplied items, rubrics, and sample comments used; no feedback line repeated.

**4. Draft**

- ☐ Template in 2.2, with both ties and all five parts.
- ☐ Inside a lecture: 5 seconds to 3 minutes, alone or in groups of 2 to 4 neighbors; anything beyond marked as a long activity, with what it needs.
- ☐ Answers: who is called on, and how answers are discussed.
- ☐ Expected answer: its content, and the most likely wrong answer if known.
- ☐ First-use note attached to the set.

**5. Validate**

- ☐ Aligned: what the LO states, at its tagged Bloom's level, as a whole or a chunk of what the tied entry asks.
- ☐ Challenging: worth the class time; every student or group produces an answer.
- ☐ Actionable: who is called on, how answers are discussed, and the expected answer.
- ☐ Feasible: fits class size, session length, and room; within the limits or marked as a long activity.
- ☐ Set check: a plan or a "no plan" mark for every LO; assessment plan and feedback lines not changed, repeated, or contradicted; first-use note attached; not all volunteers.
- ☐ Mix and spacing: technique, grouping, and time vary; in a session, gaps of 1 to 15 minutes in one account and at least one activity about every 20 minutes in another.
- ☐ Plans and first-use note returned to the user for approval.

## References

1. Felder, R. M., & Brent, R. (2016). *Teaching and learning STEM: A practical guide*. John Wiley & Sons. Chapter 6, "Active Learning" (pp. 111-129).
2. Lovett, M. C., Bridges, M. W., DiPietro, M., Ambrose, S. A., & Norman, M. K. (2023). *How learning works: 8 research-based principles for smart teaching* (2nd ed.). Jossey-Bass. Chapter 6, "What Kinds of Practice and Feedback Enhance Learning?": the research review of active learning (pp. 151-154) and the strategy "Intersperse Lectures with Active Learning" (p. 156); Appendix H, "What Are Active Learning Strategies and How Can We Use Them?" (pp. 247-249).
3. Persaud, C. (2026, August 19). *9 pedagogical approaches for higher ed explained [Plus: 40+ free strategies to motivate students]*. Top Hat. https://tophat.com/blog/pedagogy/ (accessed December 20, 2026). Used: the names, definitions, and example activities of the nine approaches.
4. Gonzalez, J. (2016, December 11). *6 powerful learning strategies you MUST share with students*. Cult of Pedagogy. https://www.cultofpedagogy.com/learning-strategies/ (accessed December 20, 2026). Used: elaboration, concrete examples, and dual coding.
5. Gonzalez, J. (2015, October 15). *The big list of class discussion strategies*. Cult of Pedagogy. https://www.cultofpedagogy.com/speaking-listening-techniques/ (accessed December 20, 2026). Used: Gallery Walk and Think-Pair-Share.
6. Social Psychology Network. (n.d.). *The jigsaw classroom*. https://www.jigsaw.org/ (accessed December 20, 2026).
7. Course slides, "Active Learning," Week 6, February 11, 2026 (unpublished).

**Source map**

- Section 1: reference 1 (sections 6.0, 6.1, 6.3, 6.5, and 6.6) and reference 2 (Chapter 6, pp. 151-154). The opening definition and 1.1 follow reference 1; the scenario in 1.1 reports a study described in reference 2. 1.2 follows reference 1 (section 6.3); its scenario is an original illustration that reports attention measurements described there. 1.3 follows reference 2, which calls the four levels "levels of active learning"; "level of engagement" is this guide's name for them, and the scenario is original. In 1.4, the first account of the 225-study review, the class-size finding, and the follow-up review are reported as reference 2 describes them, and the second account of the same review as reference 1 describes it; the two sets of figures are not merged or recomputed. The advice on balance comes from reference 1 and the finding on the share of class time from reference 2. 1.5 follows reference 1 (section 6.5); "accountability" is this guide's name for it, and the scenario is original. 1.6 follows reference 1 (sections 6.5 and 6.6); its scenario adapts advice given there.
- Section 2: the definitions of an activity and a technique, the scope, the activity plan, its two ties, and its template (2.1, 2.2) are a synthesis, written to extend the entries of [[Assessments_guide.md]]; the purposes in 2.1 follow reference 1 (sections 6.1 and 6.3) and reference 2 (p. 151 and Appendix H). In 2.3, the technique, task, grouping and time, and answers parts build on reference 1 (sections 6.1, 6.2, and 6.5); colored cards and response systems come from [[Rubrics_n_Feedback_guide.md]] 3.1. The expected answer is course practice (reference 7), with partial support from reference 1 (sections 6.2, 6.3, and 6.9: students share their answers, the instructor discusses them, and the correct answer follows soon after). The content of the first-use note follows reference 1 (Table 6.5-1, mistakes 1 and 2); returning it with the plans is synthesis. The kinds of task follow reference 1 (Table 6.1-1) and reference 4 (elaboration, concrete examples, and dual coding, as kinds of task only). Every plan in 2.4 is original. The first three weak plans show mistakes 3, 4, and 5 of reference 1 (Table 6.5-1); the fourth applies the Aligned test, which rests on reference 1 (section 6.1).
- Section 3: in 3.1, the first six rows follow reference 1 (sections 6.2, 6.4, and 6.9), with handouts that leave gaps described only as Chapter 6 describes them; think-pair-share also draws on reference 2 (p. 151 and Appendix H) and reference 5, and its 1-minute example is the review activity in section 6.9 of reference 1, which follows the same pattern without the name. Application Card, Set It Up, role-playing, and case studies follow reference 2, Appendix H, including their times. Gallery Walk follows reference 5, with the sorting version from reference 3; neither gives a time or a group size. Jigsaw follows reference 6. Three points are synthesis: the instruction for running role-playing generalizes the two examples in reference 2; requiring the whole-class share in think-pair-share follows reference 1 where reference 2 makes it optional; and ending Jigsaw with a check in place of the quiz in reference 6 keeps the assessment plan unchanged. All samples are original. The clauses for earlier-guide techniques restate those guides; reference 2 describes Minute Paper more loosely than [[Assessments_guide.md]], and the clause follows [[Assessments_guide.md]]. 3.2 follows reference 3 for names, meanings, and examples only, with the date the page showed when read; the sentence that separates an approach from a technique is this guide's. That page mixes problem-based with project-based learning, and only the definition of the named approach is kept; its example for problem-based learning is described without the name the page gives it; its example for culturally responsive teaching rests on learning styles and is omitted; the labels "not a single activity" and "long activity" are this guide's. In 3.3, the limits inside a lecture, forming groups where students sit, the signal, the benefits of pairs and groups, and the note on recitations and flipped classes follow reference 1 (sections 6.2-6.7); the 1-minute listings in "Time available" follow reference 2, Appendix H. The definition of a long activity, applying the time limit to each stretch of work, the rules by LO tags, tied entry, level of engagement, class size, and supplied items, treating Gallery Walk as a long activity and setting its time, and the rule for a missing session length or room are synthesis: decision rules built on properties the sources state, with no thresholds beyond those the sources give. Pairing techniques with kinds of LO draws on reference 1 (Table 6.2-1). The definition of a large class comes from [[Prior_Knowledge_guide.md]] and [[Assessments_guide.md]].
- Section 4 and the Appendix: a synthesis of Sections 1-3 and of the inputs defined in the four earlier guides. Session length and room as optional inputs are original to this guide. The four tests are original to this guide: Aligned reflects reference 1 (section 6.1), Challenging and Feasible reflect mistakes 3 and 4 in reference 1 (Table 6.5-1), and Actionable reflects mistake 5 and the expected answer. The set check covers mistakes 1 and 2 (first-use note), 5 (volunteers), and 6 (variety). The figures on the gap between activities come from reference 1 (sections 6.5 and 6.8) and reference 2 (p. 156) and are not merged. Both worked examples are original and continue those in the four earlier guides. The times and counts in all sample plans are example values.
- Not used: techniques that reference 1 names but explains in other chapters (peer instruction, guided reciprocal peer questioning, crisis clinics, and others), except that ConcepTests are the concept tests of [[Assessments_guide.md]] 3.2; the claims about effects in references 3 and 6; in reference 4, spaced practice, retrieval practice, and interleaving, which [[Assessments_guide.md]] uses; in reference 5, every strategy other than the two named. Embedded video and audio on references 4 and 5 were not consulted. The rest of reference 2, Chapter 6, is used in [[Rubrics_n_Feedback_guide.md]].
