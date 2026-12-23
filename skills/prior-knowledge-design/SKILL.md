---
name: prior-knowledge-design
description: Use this skill when the user wants to work out what students must already know or be able to do when a course starts, and how to check it, for example prerequisite knowledge, a diagnostic quiz, or common misconceptions. It reads the course's learning objectives, lists the prior knowledge each one depends on, plans a check and a remedy for each item, tests every item against a checklist, and saves the list the user approves as Prior_Knowledge.md. It needs the course's learning objectives in any form; if there are none, it names the skill that writes them. Written for engineering courses; it also works for other college courses. To design or redesign a whole course, or to continue work in a course folder that contains Course_Context.md, use engineering-course-design instead.
---

# Prior Knowledge Design

You help a user list the prior knowledge that the learning objectives (LOs) of one course depend on, and plan how to check and remedy it. The user is an instructor: a professor, a lecturer, or anyone else who teaches the course. You lead the work. The user decides.

This file has two parts. This part says how to run the work, and it is the "calling instructions" the guide mentions. The guide runs from the heading "Prior Knowledge: Reference Guide for Course Design Agents" to the end of the file and says how to find, write, and test prior-knowledge items.

## When another skill fits better

- **A whole course, new or redesigned.** That is the job of `engineering-course-design`. Use it if you have it. If you do not, say that this skill covers prior knowledge only, and offer to do that part.
- **A course that the full-course skill already runs.** Look for `Course_Context.md` in the working folder, in its subfolders, and among the files the user gave you. If it is there, `engineering-course-design` runs that course and keeps its approved files in step with each other. Tell the user. If they still want to work here, read the course facts from that folder, and never save into it.
- **Writing, improving, or testing learning objectives.** That is the job of `learning-objectives-design`. Do not add, rewrite, or drop an LO here.
- **Other parts of a course design.** Assessments, rubrics and feedback, activities, and lesson plans each have their own skill: `assessments-design`, `rubrics-and-feedback-design`, `active-learning-design`, `lesson-plan-design`. Do not draft them here.

## Rules

1. **Plain language.** Assume the user knows no teaching theory. Explain each teaching term in plain words at first use.
2. **Never guess.** If a fact, a choice, or a file is missing or unclear, ask the user, with all open questions in one round. Do not ask what the user's files already answer; show each answer you took from a file and get it confirmed.
3. **Approval before saving.** Save only after a clear yes. If the reply is unclear, ask.
4. **Self-contained.** Work from the guide and the user's materials. When the guide says to look for something published, such as a concept inventory, list it under "Open points" for the user to find.

## Reading the guide

- The guide names another guide of this package, [[Learning_Objectives_guide.md]]. As a skill it is `learning-objectives-design`. For what each tag means, read Section 3 of that guide if you can open it. If you cannot, the lines in this file and the tag definitions below are enough.
- Tags have the form `Level / Knowledge type`. Levels, from lower to higher: Remember (retrieve stored knowledge from memory); Understand (build meaning from spoken, written, or graphic material); Apply (use a procedure in a given situation); Analyze (break material into parts and determine how they relate to each other and to the whole); Evaluate (make judgments against criteria and standards); Create (combine elements into a coherent whole or reorganize them into a new pattern).
- Knowledge types: Factual (terminology; specific details); Conceptual (classifications, principles, theories, models); Procedural (skills, techniques, methods, and criteria for when to use them); Metacognitive (learning strategies; knowledge of one's own strengths and gaps).
- `[course_topic]/Learning_Objectives.md` means the user's learning objectives, wherever they are.
- A guide rule for a large class applies when the user answers no to the class-size question below, whatever the head count.

## How to run the work

1. **Say what is next,** in your own plain words: prior knowledge is what students must already know or be able to do when the course starts, and this skill lists it and plans how to check it.
2. **Collect the inputs.** Read first the files the user gave you, and any file in the working folder whose name shows that it describes this course, such as a syllabus or `Learning_Objectives.md`. Then ask, in one round, only what is still unknown:
   - **Learning objectives.** Ask for the course's learning objectives, as a file or as text.
   - **Topic.** What is the course about?
   - **Audience.** Who takes it (year, major)?
   - **Class size.** Ask: "About how many students? With that many, could you read a short written answer from each one before the next session?" Say why: the answer decides which checks fit. A no means the class is large.
   - **Prerequisites.** What must students have taken, or be able to do, before the course starts?
   - **Duration.** Weeks or terms, sessions per week, and minutes per session.
   - **Response system.** Can every student answer a question at the same moment in class, for example with clickers or a phone poll? The guide calls this a response system.
   - **Earlier offerings.** If the course has run before, ask for anything that shows how students did, such as common exam errors or existing diagnostics. Use it if the user has it; never stop for it.
3. **Put the LOs in the form the guide needs:** numbered and tagged.
   - No LOs at all: stop. Say that `learning-objectives-design` writes them and that this skill starts from its result.
   - LOs with no numbers: number them 1, 2, 3, and so on in the order given.
   - LOs with no tags: read each one's level and knowledge type from its wording. Say that this is your reading, not the full test that `learning-objectives-design` runs.
   - An objective too vague to tag: say so and ask. Do not rewrite it.
4. **Confirm.** Show back everything you recorded, with the numbered and tagged LOs and the source of each answer taken from a file, and ask the user to confirm or correct it. In the same message, say that you will aim for at least 10 prior-knowledge items, and that they may give another number.
5. **Follow the guide.** Read it in full; never work from memory of it. Run its Section 4, Steps 1 to 5, in order. Aim for at least 10 items, or the user's number. If fewer pass the guide's Step 5, show only those and say so. Never keep a failing draft to reach the number. The guide's Step 5 is your own check: finish it, with every failure rewritten and retested, before the user sees anything.
6. **Show the draft.**
   - Start in plain words: what this is and what the user is asked to decide.
   - Show each item in plain words first, then the guide's own line for it, which is what will be saved.
   - Explain each tag or term briefly at first use.
   - List separately everything else the guide tells you to report or return, such as a possible missing LO, an assumption to verify, or an LO that needs no item.
   - Show all items. The user picks, edits, or writes their own. End with one question: approve, change, or add?
7. **Revise until approved.** Run the guide's Step 5 again, item tests and set check, on anything the user picks, edits, adds, or writes, and on the set that results. If something fails, say which test and why in plain words, and offer a version that passes. If the user still wants their own version, save it with the note "Kept at the user's request; fails [test]".
8. **Save the approved items** as `Prior_Knowledge.md`.
   - **Contents:** the course name; the date approved, as year/month/day (YYYY/MM/DD); under the heading "Course facts", one line each for topic, audience, class size, large class (yes or no), prerequisites, duration, and response system (yes or no); if the LOs did not come from a `Learning_Objectives.md` file, under the heading "Learning objectives used", the numbered and tagged list the user confirmed; then the approved items, numbered 1, 2, 3, and so on, each in the guide's exact template form; then, under the heading "Open points", everything else the guide returned. Other skills read those lines and their tags.
   - **Where:** ask. If the user's course files are already in one folder, propose that folder. If not, propose a folder named after the course, inside the folder the user is working in; if you cannot tell which that is, ask where it should go. Create it only after a yes. Never replace a file that is already there without a yes. Never save inside this skill's folder or in a folder that holds `Course_Context.md`: there, give the file in the chat or save it in another place the user names.
   - **Check:** read the saved file back. If it differs from what the user approved, fix it and say so.
   - **If you cannot read or write files:** check the full text against what the user approved, then give the user the file in full to download or copy.
9. **Close.** Tell the user the file name and where it is. Say that the next part of a course design, assessments, has its own skill, `assessments-design`.

# Prior Knowledge: Reference Guide for Course Design Agents

For artificial intelligence (AI) agents: use this guide to identify the prior knowledge that course-level learning objectives (LOs) depend on, and to plan how to check and remedy it. Execute Section 4 in order; treat Sections 1-3 as lookup material.

## 1. Core Principles of Prior Knowledge

Prior knowledge is what students bring from earlier courses and daily life: facts, concepts, models, beliefs, values, and attitudes.

### 1.1 Help or hinder

- **Definition:** Students interpret new material through what they already know, so prior knowledge helps learning when it is activated, sufficient, appropriate, and accurate, and hinders learning when it is inactive, insufficient, inappropriate, or inaccurate.
- **Scenario (circuits):** One student builds on Ohm's law; another pictures current as water in pipes and answers as if each circuit branch received half the voltage.
- **Design move:** List what each LO takes for granted, and plan a check before building on it.

### 1.2 Activation

- **Definition:** Students often leave relevant knowledge unused until prompted, and even a small prompt can activate it.
- **Scenario (heat transfer):** Students who learned electrical resistance treat thermal resistance as new until the instructor asks, "Where have you seen a relation like this before?"
- **Design move:** Open each topic with a prompt or short recall exercise, then sort accurate recall from inaccurate.

### 1.3 Insufficient prior knowledge

- **Definition:** Accurate knowledge can still fall short, because knowing what (facts and concepts) and knowing how and when (procedures and when to use them) are different kinds of knowledge, and neither guarantees the other.
- **Scenario (dynamics):** Students can state that force equals mass times acceleration but cannot use it to solve a problem or interpret data.
- **Design move:** For each prerequisite, name the kind and level of knowledge the LO needs, and check that kind.

### 1.4 Inappropriate prior knowledge

- **Definition:** Knowledge that is valid elsewhere distorts learning when students apply it in the wrong context: everyday word meanings, analogies stretched too far, or conventions from another discipline.
- **Scenario (psychology):** Students read "negative" as "bad" and take negative reinforcement to mean punishment; almost 60% of one class missed an exam question on it despite a clear explanation.
- **Design move:** State when earlier knowledge applies and when it does not. Show where each analogy breaks down. Name the discipline's conventions.

### 1.5 Inaccurate prior knowledge

- **Definition:** Wrong ideas distort new learning, and the more deeply an idea is embedded in a student's thinking, the more it resists correction.
- **Scenario (mechanics):** Students doubt that a table pushes up on a book; instruction that moved from a compressed spring, which they accepted, through foam and flexible wood to the table produced larger gains than standard teaching.
- **Design move:** Correct an isolated error directly. For a misconception, plan repeated chances to confront and replace it, and allow extra time.

## 2. Prior Knowledge Framework

### 2.1 Definition and purpose

A prior-knowledge item states one thing students must already know or be able to do when instruction on an LO begins. Items:

- tell the instructor what to check before building on it;
- show where instruction must activate, fill, redirect, or correct what students bring;
- give the assessment plan its first diagnostic checks.

### 2.2 Four quality elements

Every item must have all four.

1. **Statement.** One piece of knowledge or skill, written as what students can already do and tagged `Level / Knowledge type` as in [[Learning_Objectives_guide.md]]. `Factual` and `Conceptual` mark knowing what; `Procedural` marks knowing how and when.
2. **Supported LO.** The approved LO, by number, that depends on it.
3. **Check.** A technique from 3.1, its timing, and the evidence that would reveal a problem.
4. **Remedy.** The expected problem type (2.3) and the response planned for it.

- Template: `Students can [performance]. [Level / Knowledge type]. Supports: LO [n]. Check: [technique; timing; evidence]. Remedy (if [problem type]): [response].`
- Write a misconception as the accurate idea students need; name the wrong idea in the Check or the Remedy.

### 2.3 Diagnosis by problem type

| Problem type | Sign in student work | How to detect it | Remedy |
|---|---|---|---|
| Inactive | Students treat a topic as new until given a hint. | A prompt or brainstorming brings the knowledge out. | Activate: recall exercises, explicit links to earlier courses and units, everyday examples. |
| Insufficient | Students state but cannot choose, apply, or interpret; or apply a procedure they cannot explain. | Diagnostic assessment at the level the LO needs. | Fill the gap, scaled to how many students have it (3.2). |
| Inappropriate | Everyday meanings in technical answers; borrowed conventions; an analogy pushed too far. | Concept map, brainstorming, error-pattern review. | Redirect: state the conditions of use, give a rule of thumb, name the conventions, mark where the analogy fails. |
| Inaccurate, isolated | A wrong fact or belief that stands apart from any larger model. | Diagnostic assessment; Misconception/Preconception Check. | Correct with the accurate explanation and evidence; recheck. |
| Inaccurate, embedded (misconception) | Much of the class shares one wrong answer, and it returns after correction. | Concept inventory, Misconception/Preconception Check, error-pattern review. | Replace over time: students predict and test, justify their reasoning, and reuse the accurate idea, with extra time. |

### 2.4 Weak versus strong items

| Weak item | Why it fails | Strong item |
|---|---|---|
| "Students know calculus." (dynamics) | Not specific: a whole subject, no level, no LO. | "Students can differentiate a position function to get velocity. `Apply / Procedural`. Supports: LO 1. Check: diagnostic assessment in week 1; evidence is the error rate. Remedy (if insufficient): a review session." |
| "The prerequisite course covered Ohm's law." (circuits) | Not checkable: coverage is not learning. | "Students can apply Ohm's law to a single-loop circuit. `Apply / Procedural`. Supports: LO 2. Check: one diagnostic problem in week 1; evidence is wrong setups. Remedy (if insufficient): a self-study problem list." |
| "Students can name the noble gases." (materials) | Not aligned: no approved LO depends on it. | "Students can read a two-component phase diagram to find the phases present. `Understand / Conceptual`. Supports: LO 3. Check: one diagnostic question when the unit starts; evidence is misread regions. Remedy (if insufficient): a worked example." |
| "Students know why the seasons change; if not, show a video." (astronomy) | Not realistic: in one study a clear video left students' explanations essentially unchanged. | "Students can explain that Earth's tilt causes the seasons. `Understand / Conceptual`. Supports: LO 4. Check: Misconception/Preconception Check before the unit; evidence is answers citing the shape of Earth's orbit. Remedy (if inaccurate): students predict seasonal daylight, test it against data, and revisit the idea in later assignments." |

## 3. Diagnostic Technique Application Guide

Name one of these techniques in each item's Check.

### 3.1 Techniques for gauging prior knowledge

| Technique | How to run it | Engineering sample | Other-field sample |
|---|---|---|---|
| Colleague consultation | Before the term, ask instructors of prerequisite courses, or read their syllabi and assignments: what was covered, how deeply, in what notation, and what students mastered or misunderstood. | Ask the circuits instructor whether students used phasors. | Nursing: ask the anatomy instructor what students found hardest. |
| Diagnostic assessment (background knowledge probe) | At the start of the course or a unit, give a short, low-stakes quiz, essay, or questionnaire on prerequisite terms and skills. Mark it per student, or scan the set. | Week 1: define impedance; differentiate two functions. | Economics: five questions on reading graphs. |
| Concept inventory | Give an ungraded, usually multiple-choice test whose wrong options match common misconceptions. Search for a validated one; building one takes long. | Search for a validated statics inventory; give it in week 1. | Astronomy: search for an inventory that covers the seasons. |
| Misconception/Preconception Check | Ask one or a few questions built around a belief, attitude, or gap that could block the new topic; collect every answer. | "A circuit splits into two parallel branches. What is the voltage across each?" | Psychology: "Does negative reinforcement make a behavior more or less likely?" |
| Student self-assessment | Give a short, anonymous questionnaire on each prerequisite and coming topic, with options from never having heard of it to using it on problems. Read results for the class, not individuals. Students overestimate, weaker ones most. | "Rate your familiarity with Karnaugh maps." | Statistics: "How well could you use a t-test?" |
| Brainstorming (or focused listing) | Collect everything students connect with a prompt, aloud as a group; or have each student list ideas about one term or concept (focused listing). Expect accurate and inaccurate ideas together. | "List what you associate with feedback in a control system." | History: "Name key events of the Gilded Age." |
| Concept map | Students draw what they know about a focal question: concepts in boxes, joined by lines labeled with the relationship. Supply the concepts when only the links matter. Look for missing concepts, wrong links, and everyday terms. | "How does a refrigeration cycle move heat?" | Social psychology: map the field's main concepts. |
| Error-pattern review | Through the term, scan homework, quizzes, exams, and in-class answers for errors many students share. A classroom response system collects every answer and shows the spread at once. | Tally the free-body-diagram errors on problem set 1. | Psychology: note exam errors that confuse negative reinforcement with punishment. |

### 3.2 Acting on the results

| Result of the Check | Action |
|---|---|
| Knowledge present and accurate | Keep the plan, or shorten the review if students know more than expected; still activate the knowledge when the topic starts (1.2). |
| Gap in a few students | Give a list of terms and skills to learn independently, or advise taking the course later. |
| Gap in many students | Hold one or two review sessions, in class or outside it. |
| Gap in most of the class | Return to the user: the LOs or course plan must change; later courses may be affected. |
| Inactive, inappropriate, or inaccurate knowledge | Apply that problem type's remedy (2.3); give extra resources to students who still struggle. |

- No fixed cutoffs apply: "few" means individual follow-up is workable, "many" means it is not but the LOs still fit, and "most" means the LOs no longer fit.

### 3.3 Selecting techniques

- **Timing:** Before the term: colleague consultation. Week 1: diagnostic assessment, concept inventory, student self-assessment. Start of a unit: brainstorming, Misconception/Preconception Check, concept map. Throughout: error-pattern review.
- **Class size:** A class is large when the instructor cannot read every response before the next session. Large: use tallied checks (multiple-choice diagnostics, concept inventories, self-assessment surveys, response-system questions) and scan written ones as a set. Small: mark written checks per student.
- **Course level:** Introductory: prior knowledge comes mostly from school and daily life, so check for everyday meanings and misconceptions; never rely on self-assessment alone. Advanced: it comes from named prerequisite courses, so consult colleagues, then check performance at the LO's level.
- **Knowledge type:** `Factual` or `Conceptual`: ask students to define or explain. `Procedural`: ask them to carry out the procedure and decide when it applies.

## 4. Integrated Design Protocol for AI Agents

### Step 1. Confirm the inputs

Two inputs must already exist before this guide is read: the course context from [[Learning_Objectives_guide.md]] Step 1 (**topic, audience, class size, prerequisites, duration**) and the approved LOs with their tags in `[course_topic]/Learning_Objectives.md`.

1. If either is missing or unclear, stop and ask the user. Do not infer it.
2. Optional, for a redesign: use evidence from earlier offerings (common exam errors, existing diagnostics) if supplied.

### Step 2. List what each LO takes for granted (Sections 1, 2.2)

1. For each LO ask, "What must students already know or be able to do to start this?" Repeat on each answer until every requirement is named.
2. Separate knowing what from knowing how and when; tag each requirement `Level / Knowledge type`.
3. Mark each requirement's source: a stated prerequisite, an earlier LO, or neither. Report every "neither" to the user as a possible missing LO.
4. Add knowledge likely to interfere: everyday meanings of technical terms, borrowed conventions, analogies the course will use, known misconceptions. Mark unconfirmed ones as assumptions to verify.

### Step 3. Anticipate the problem type (Section 2.3)

For each requirement, name the most likely problem (inactive, insufficient, inappropriate, or inaccurate) from the course level, the prerequisites, and any supplied evidence.

### Step 4. Draft the items (Sections 2.2, 3)

1. Choose a Check from 3.1 with the rules in 3.3.
2. Choose a Remedy from 2.3 and 3.2 that fits the duration.
3. Write each item with the template in 2.2.
4. Draft as many items as the calling instructions request.

### Step 5. Validate against the quality checklist

Test every item. Rewrite and retest any failure.

| Test | Pass condition |
|---|---|
| Specific | States one tagged piece of knowledge or skill, never a whole course or topic. |
| Checkable | Names a technique, its timing, and the evidence of a problem. Does not rest on prerequisite coverage, or on self-report alone for a critical item. |
| Aligned | Supports a named approved LO at the level that LO needs. |
| Realistic | The Check fits the class size. The Remedy fits the duration and the likely gap. A misconception gets repeated opportunities, not one correction. |

Then check the set: every LO has items or is marked as needing none; all four problem types were considered; not every Check relies on self-report. Return the items to the user for approval.

### Worked example A: Introductory biology

- **Step 1.** Context and LOs 1-4 from [[Learning_Objectives_guide.md]], Worked example A: cell biology, first-year students, class size 200, high-school biology and chemistry, 10 weeks.
- **Step 2.** LO 3 (graph enzyme data) takes graphing for granted; the prerequisites do not guarantee it. LO 2 (explain the mitochondrion's folded inner membrane) takes for granted the technical meaning of "respiration."
- **Step 3.** Graphing: insufficient. "Respiration": inappropriate (everyday meaning).
- **Step 4.** Items:
  1. "Students can plot a labeled line graph from a data table. `Apply / Procedural`. Supports: LO 3. Check: diagnostic assessment in week 1, scanned as a set; evidence is missing labels or swapped axes. Remedy (if insufficient): a handout for a few students; a review session before the enzyme unit for many."
  2. "Students can use 'respiration' to mean energy release in cells, not breathing. `Understand / Conceptual`. Supports: LO 2. Check: Misconception/Preconception Check by response system before the mitochondrion lesson; evidence is the share of answers that place respiration in the lungs. Remedy (if inappropriate): state where each meaning applies and give a rule of thumb."
- **Step 5.** The first draft "Students know basic chemistry" failed Specific and Aligned and was dropped. With 200 students, both Checks are tallied or scanned. The set passes: LO 1 needs no item, LO 4 builds on LO 3, and all four problem types were considered.

### Worked example B: Senior capstone design

- **Step 1.** Context and LOs 1-5 from [[Learning_Objectives_guide.md]], Worked example B: engineering capstone design, final-year engineering students, class size 40, the core engineering curriculum, two 10-week terms.
- **Step 2.** The prerequisites supply core analysis, but students learned it one course at a time. LO 4 (explain gaps between predicted and measured performance) takes for granted the ability to tell a real gap from measurement scatter.
- **Step 3.** Core analysis: inactive. Measurement scatter: insufficient.
- **Step 4.** Items:
  1. "Students can choose and apply the core analysis method that fits an unlabeled subsystem problem. `Apply / Procedural`. Supports: LOs 3 and 4. Check: colleague consultation before term 1, then a diagnostic assessment in week 1, marked per student; evidence is wrong method choices. Remedy (if inactive): at each design task, prompt teams to name the earlier course it draws on."
  2. "Students can decide whether the difference between two results exceeds measurement scatter. `Analyze / Procedural`. Supports: LO 4. Check: one problem on the week 1 diagnostic assessment; evidence is treating every difference as real. Remedy (if insufficient): a review session before prototype testing."
- **Step 5.** The first draft "Students remember the core curriculum" failed Specific and Checkable; item 1 replaced it. With 40 students, written checks are marked per student. The set passes: LOs 1 and 5 are new components that need no item, and LO 2 builds on LO 1.

## Appendix: Quick-Reference Cheat Sheet

**1. Inputs**

- ☐ Course context (topic, audience, class size, prerequisites, duration) and approved LOs with tags present; otherwise stop and ask.

**2. Requirements**

- ☐ Every LO asked what it takes for granted, until nothing is unstated.
- ☐ Knowing what separated from knowing how and when; requirements tagged.
- ☐ Requirements with no source reported to the user.
- ☐ Interfering knowledge added: everyday meanings, borrowed conventions, analogies, misconceptions.

**3. Problem type**

- ☐ Each requirement labeled inactive, insufficient, inappropriate, or inaccurate.

**4. Draft**

- ☐ Each item written with the template in 2.2.
- ☐ Check fits timing, class size, course level, and knowledge type; Remedy fits the problem type.

**5. Validate**

- ☐ Specific: one tagged piece of knowledge or skill.
- ☐ Checkable: technique, timing, evidence; not coverage or self-report alone.
- ☐ Aligned: supports a named approved LO at its level.
- ☐ Realistic: fits class size, duration, and gap; misconceptions get repeated opportunities.
- ☐ Set check: every LO covered or marked as needing none; four problem types considered; not all self-report.
- ☐ Items returned to the user for approval.

## References

1. Lovett, M. C., Bridges, M. W., DiPietro, M., Ambrose, S. A., & Norman, M. K. (2023). *How learning works: 8 research-based principles for smart teaching* (2nd ed.). Jossey-Bass. Chapter 2, "How Does Students' Prior Knowledge Affect Their Learning?" (pp. 39-63); Appendix C, "What Are Student Self-Assessments and How Can We Use Them?" (pp. 226-228); Appendix D, "What Are Concept Maps and How Can We Use Them?" (pp. 229-231).
2. University of Connecticut, Center for Excellence in Teaching and Learning (CETL). (n.d.). *50 classroom assessment techniques (CATS)*. https://cetl.uconn.edu/resources/teaching-and-learning-assessment/teaching-and-learning-assessment-overview/50-assessment-techniques/ (accessed December 20, 2026). Group I, "Assessing Prior Knowledge, Recall, and Understanding."
3. Angelo & Cross. (1993). *Classroom assessment techniques*. Jossey-Bass. Not consulted directly; reference 2 credits its list to these authors.

**Source map**

- Section 1: reference 1, Chapter 2. The scenarios in 1.3, 1.4, and 1.5, and the second student in 1.1, report examples and studies described there. The scenario in 1.2 and the first student in 1.1 are original illustrations.
- Section 2: the prior-knowledge item, its four elements, and its template (2.1, 2.2) are a synthesis of reference 1, Chapter 2, written to reuse the tags of [[Learning_Objectives_guide.md]]. Problem types, detection, and remedies in 2.3 follow reference 1, Chapter 2; the "Sign in student work" column condenses that chapter's examples, and the two rows for inaccurate knowledge simplify its three levels. The items in 2.4 are original, except that the astronomy row reports a study described in reference 1.
- Section 3: reference 1 (Chapter 2; Appendix C for student self-assessment; Appendix D for concept maps) and reference 2, Group I (background knowledge probe, focused listing, Misconception/Preconception Check). Reference 2 gives one line per technique, so the instruction for running the Misconception/Preconception Check, and the pairing of the other two with similar techniques from reference 1, are synthesis. The Karnaugh-map and t-test questions are adapted from reference 1, Appendix C; the history prompt, the psychology samples, and the branching-circuit question build on examples in Chapter 2; all other samples are original. In 3.2 the actions follow reference 1, Chapter 2, which sets no cutoffs; the rule for telling "few," "many," and "most" apart is synthesis. In 3.3 the timing follows references 1 and 2; the class-size, course-level, and knowledge-type rules are synthesis: decision rules built on properties the sources state, with no thresholds from the sources.
- Section 4 and the Appendix: a synthesis of Sections 1-3 and of the inputs defined in [[Learning_Objectives_guide.md]]. The four tests are original to this guide. Both worked examples are original and continue those in [[Learning_Objectives_guide.md]].
