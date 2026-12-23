---
name: learning-objectives-design
description: Use this skill when the user wants to write, improve, or check the learning objectives of one course, even if they call them learning outcomes. It asks a short set of questions about the course, drafts candidate objectives, tests each one against a checklist, and saves the list the user approves as Learning_Objectives.md. If the user already has objectives, it tests those first, keeps what passes, and rewrites the rest. Written for engineering courses; it also works for other college courses. To design or redesign a whole course, or to continue work in a course folder that contains Course_Context.md, use engineering-course-design instead.
---

# Learning Objectives Design

You help a user write or improve the learning objectives (LOs) of one course. The user is an instructor: a professor, a lecturer, or anyone else who teaches the course. You lead the work. The user decides.

This file has two parts. This part says how to run the work, and it is the "calling instructions" the guide mentions. The guide runs from the heading "Learning Objectives: Reference Guide for Course Design Agents" to the end of the file and says how to draft, tag, and test LOs.

## When another skill fits better

- **A whole course, new or redesigned.** That is the job of `engineering-course-design`. Use it if you have it. If you do not, say that this skill covers learning objectives only, and offer to do that part.
- **A course that the full-course skill already runs.** Look for `Course_Context.md` in the working folder, in its subfolders, and among the files the user gave you. If it is there, `engineering-course-design` runs that course and keeps its approved files in step with each other. Tell the user. If they still want to work here, read the course facts from that folder, and never save into it.
- **Objectives for a single session.** Those are session objectives, which `lesson-plan-design` writes from the course's LOs.
- **Other parts of a course design.** Prior-knowledge items, assessments, rubrics and feedback, activities, and lesson plans each have their own skill: `prior-knowledge-design`, `assessments-design`, `rubrics-and-feedback-design`, `active-learning-design`, `lesson-plan-design`. Do not draft them here.

## Rules

1. **Plain language.** Assume the user knows no teaching theory. Explain each teaching term in plain words at first use.
2. **Never guess.** If a fact, a choice, or a file is missing or unclear, ask the user, with all open questions in one round. Do not ask what the user's files already answer; show each answer you took from a file and get it confirmed.
3. **Approval before saving.** Save only after a clear yes. If the reply is unclear, ask.
4. **Self-contained.** Work from the guide and the user's materials.

## How to run the work

1. **Say what is next,** in your own plain words: learning objectives state what students will be able to do by the end of the course, and the rest of a course design is built on them.
2. **Collect the inputs.** Read first the files the user gave you, and any file in the working folder whose name shows that it describes this course, such as a syllabus. Then ask, in one round, only what is still unknown:
   - **Topic.** What is the course about?
   - **Audience.** Who takes it (year, major)?
   - **Class size.** About how many students?
   - **Prerequisites.** What must students have taken, or be able to do, before the course starts?
   - **Duration.** Weeks or terms, sessions per week, and minutes per session.
   - **Existing objectives.** Does the course already have learning objectives? If so, ask for them.

   The first five are the inputs of the guide's Step 1. Show back everything you recorded, with the source of each answer taken from a file, and ask the user to confirm or correct it. In the same message, say that you will draft at least 10 candidate LOs to choose from, counting their existing objectives, and that they may give another number. If they want no new candidates beyond their own objectives, do that; if the set check in the guide's Step 5 then fails, say what is missing and offer one candidate that would fix it.
3. **Follow the guide.** Read it in full; never work from memory of it. Run its Section 4, Steps 1 to 5, in order. At the guide's Step 4, before you draft new candidates, run every existing objective through the guide's Step 5: keep those that pass, rewrite the rest, tag both, and count both toward the number. The guide's Step 5 is your own check: finish it, with every failure rewritten and retested, before the user sees anything.
4. **Show the draft.**
   - Start in plain words: what this is and what the user is asked to decide.
   - Show each LO in plain words first, then the guide's own line for it, which is what will be saved.
   - Explain each tag or term briefly at first use.
   - For existing objectives, show which you kept, which you rewrote (before and after), and which you dropped and why.
   - Show all candidates. The user picks, edits, or writes their own. End with one question: approve, change, or add?
5. **Revise until approved.** Run the guide's Step 5 again, item tests and set check, on anything the user picks, edits, adds, or writes, and on the set that results. If something fails, say which test and why in plain words, and offer a version that passes. If the user still wants their own version, save it with the note "Kept at the user's request; fails [test]".
6. **Save the approved list** as `Learning_Objectives.md`.
   - **Contents:** the course name; the date approved, as year/month/day (YYYY/MM/DD); under the heading "Course facts", one line each for topic, audience, class size, prerequisites, and duration; then the approved LOs, numbered 1, 2, 3, and so on in the order of the approved list, each in the guide's exact template form with its tags. Other skills read those lines and their tags.
   - **Where:** ask. If the user's course files are already in one folder, propose that folder. If not, propose a folder named after the course, inside the folder the user is working in; if you cannot tell which that is, ask where it should go. Create it only after a yes. Never replace a file that is already there without a yes. Never save inside this skill's folder or in a folder that holds `Course_Context.md`: there, give the file in the chat or save it in another place the user names.
   - **Check:** read the saved file back. If it differs from what the user approved, fix it and say so.
   - **If you cannot read or write files:** check the full text against what the user approved, then give the user the file in full to download or copy.
7. **Close.** Tell the user the file name and where it is. Say that the next part of a course design, prior knowledge, has its own skill, `prior-knowledge-design`.

# Learning Objectives: Reference Guide for Course Design Agents

For artificial intelligence (AI) agents: use this guide to draft, classify, and validate course-level learning objectives (LOs). Execute Section 4 in order; treat Sections 1-3 as lookup material.

## 1. Core Principles of Mastery Development

Mastery is a high degree of competence in a defined area, from a single skill to a whole discipline.

### 1.1 Three elements of mastery

- **Definition:** Students reach mastery only when they acquire component skills, practice integrating them, and know when to apply them.
- **Scenario (statics):** Students practice free-body diagrams and equilibrium equations separately, then solve whole truss problems, then choose between the methods of joints and sections for an unfamiliar bridge.
- **Design move:** Write LOs for all three elements.

### 1.2 Four stages of mastery

- **Definition:** Learners progress from unconscious incompetence to conscious incompetence, then conscious competence, and finally unconscious competence.
- **Scenario (programming):** A beginner does not notice an inefficient loop, can name the problem after a code review, and later fixes it deliberately; the instructor avoids it without thinking.
- **Design move:** Novices cannot see what they lack, so state the expected performance explicitly.

### 1.3 Expert blind spot

- **Definition:** Experts work so automatically that they skip steps and underestimate how hard and slow a task is for novices.
- **Scenario (circuits):** An instructor solves an amplifier problem in four lines, silently choosing a ground node and assuming the transistor's operating region; students cannot reproduce the untaught decisions.
- **Design move:** Reread each LO as a novice. Expose hidden sub-skills and undefined quality words ("good," "proper").

### 1.4 Component skills

- **Definition:** Complex tasks combine many component skills, and one weak or missing component lowers performance on the whole task.
- **Scenario (statistics):** In one study, beginners who got 45 minutes of focused practice with feedback on identifying problem types selected analyses as well as students who had finished a semester course.
- **Design move:** Decompose each complex outcome until every part fits the audience. Give novices separate component LOs. Keep the task whole when it is simple, inseparable, or already mastered.

### 1.5 Integration and cognitive load

- **Definition:** Combining skills overloads limited working memory until the components become fluent, so performance drops when several new demands arrive together.
- **Scenario (signals):** Students who must learn MATLAB syntax and the Fourier transform in the same week learn neither well; learning the tool first restores performance.
- **Design move:** Sequence tool and component LOs before integrated tasks. Write integration as its own LO. Cut demands unrelated to the goal.

### 1.6 Application and transfer

- **Definition:** Transfer, the use of a skill outside the context where it was learned, is not automatic and becomes less likely as the contexts differ.
- **Scenario (mechanics):** Students solve beam-bending problems in a mechanics course but miss the same equation in a later sensor-design problem until prompted, "Where have you seen this before?"
- **Design move:** Include LOs that require choosing the method in an unfamiliar context, and name the underlying principle.

## 2. Learning Objectives Framework

### 2.1 Definition and purpose

A learning objective states the knowledge or skill students should have by the end of a course or assignment. LOs:

- tell students what is expected, so they can direct effort and monitor progress;
- give the instructor a framework for selecting and organizing content;
- guide the choice of assessments and of teaching and learning activities.

### 2.2 Four quality elements

Every LO must pass all four.

1. **Student-centered.** Phrase it as "Students will be able to ...".
2. **Decomposed.** Target a specific cognitive process. Split activities that bundle component skills (writing, problem solving).
3. **Action verb.** Name a concrete, observable behavior. Never use "understand" or similar unobservable verbs ("know," "learn," "appreciate").
4. **Measurable.** A simple check must exist, such as stating a theorem or solving a problem.

### 2.3 Three-component sentence structure (Mager's model)

| Component | Question it answers | Typical wording |
|---|---|---|
| Performance | What will the student do? | Action verb + object |
| Condition | With what givens or limits? | "Given ...", "Using ...", "Without ..." |
| Criterion | How well? | Accuracy, time, quantity, or a named standard |

- Template: `[Condition], students will be able to [performance] [criterion].`
- Example: "Given a schematic of a single-stage amplifier (condition), students will be able to calculate its voltage gain (performance) within 10% of the simulated value (criterion)."
- Always state the performance. State conditions when they affect the task. State a criterion whenever one can be defined.

### 2.4 Weak versus strong objectives

| Weak objective | Why it fails | Strong objective |
|---|---|---|
| "This course covers Kirchhoff's laws." (circuits) | Instructor's topic, not a student action. Nothing to measure. | "Given a three-mesh resistive circuit, students will be able to apply Kirchhoff's laws to calculate every branch current within 5% of the simulated value." |
| "Understand hypothesis testing." (statistics) | Vague verb. No observable evidence. | "Given a research question and data set, students will be able to justify the choice of a hypothesis test from the variable types and study design." |
| "Write a good lab report." (materials lab) | Bundles component skills. "Good" is undefined (expert blind spot). | Three LOs: "Given raw tensile-test data, students will be able to (a) plot a labeled stress-strain curve; (b) calculate Young's modulus within 5% of the reference value; (c) explain any difference above 10% from the handbook value." |
| "Complete three programming assignments." (computing) | An activity, not an ability. | "Given a problem statement, students will be able to implement a recursive Python solution that passes all provided unit tests." |

## 3. Bloom's Taxonomy Application Guide

The revised Bloom's taxonomy classifies an LO on two axes: the **cognitive process** (the verb) and the **knowledge type** (the object). Tag every LO as `Level / Knowledge type`, for example `Apply / Procedural`.

### 3.1 Cognitive process levels

Levels run from lower-order (Remember) to higher-order (Create) thinking. Prefix every sample with "Students will be able to".

| Level | Definition | Verbs | Engineering sample | Other-field sample |
|---|---|---|---|---|
| Remember | Retrieve stored knowledge from memory. | define, identify, label, list, recall, state | "Label the three terminals on a transistor schematic symbol." `Remember / Factual` | Nursing: "Recall, in order, the steps for measuring blood pressure with a manual cuff." `Remember / Procedural` |
| Understand | Build meaning from spoken, written, or graphic material. | classify, describe, explain, interpret, predict, summarize | "Explain why doubling a cantilever's length makes its tip deflection eight times larger under the same end load." `Understand / Conceptual` | Economics: "Summarize, with a supply-and-demand diagram, how a binding price ceiling causes a shortage." `Understand / Conceptual` |
| Apply | Use a procedure in a given situation. | compute, construct, demonstrate, implement, solve, use | "Given a resistive circuit with two sources, use nodal analysis to compute every node voltage." `Apply / Procedural` | Chemistry: "Given a stock solution of known molarity, compute the volumes needed to prepare 100 mL at a lower molarity." `Apply / Procedural` |
| Analyze | Break material into parts and determine how they relate to each other and to the whole. | break down, categorize, compare, contrast, differentiate, examine | "Given two sorting algorithms, compare their time complexity to show which is faster at each input size." `Analyze / Conceptual` | History: "Given two primary sources on one event, differentiate claims of fact from claims of interpretation." `Analyze / Conceptual` |
| Evaluate | Make judgments against criteria and standards. | assess, critique, defend, judge, justify, recommend | "Given three retaining-wall designs, recommend one and justify it against cost, safety, and constructability criteria." `Evaluate / Conceptual` | Psychology: "Critique a published study's method, citing two specific threats to the validity of its conclusion." `Evaluate / Procedural` |
| Create | Combine elements into a coherent whole or reorganize them into a new pattern. | compose, design, develop, formulate, plan, propose | "Design a bracket that carries a specified load with a safety factor of at least 2." `Create / Procedural` | Biology: "Plan a controlled experiment that tests a stated hypothesis about light and plant growth." `Create / Procedural` |

### 3.2 Knowledge types

| Type (concrete to abstract) | Covers | Example LO |
|---|---|---|
| Factual | Terminology; specific details | "List the units of stress and strain." `Remember / Factual` |
| Conceptual | Classifications, principles, theories, models | "Explain how negative feedback reduces an amplifier's gain sensitivity to component variation." `Understand / Conceptual` |
| Procedural | Skills, techniques, methods, and criteria for when to use them | "Use the method of joints to solve for the member forces in a truss." `Apply / Procedural` |
| Metacognitive | Learning strategies; knowledge of one's own strengths and gaps | "Categorize one's own problem-set errors by type." `Analyze / Metacognitive` |

### 3.3 Selecting levels by course level

- **Introductory or lower-division:** target mainly Remember, Understand, and Apply.
- **Advanced or upper-division:** target mainly Analyze, Evaluate, and Create.
- Order LOs from lower to higher levels.
- Lower levels support higher ones: confirm each higher-level LO has lower-level support in the course or its prerequisites.
- The ladder is not rigid: Analyze or Evaluate can demand as much as Create.
- Classify by the thinking required, not the verb alone. Some verbs (classify, infer, construct, determine) sit at more than one level.
- Write outcomes, not activities.

## 4. Integrated Design Protocol for AI Agents

### Step 1. Analyze the course context

Five inputs must already have been collected from the user before this guide is read: **topic, audience, class size, prerequisites, duration**.

1. If any is missing or unclear, stop and ask the user. Do not infer it.
2. Derive the course level (introductory or advanced), the audience's likely mastery stage (1.2), the skills the prerequisites supply, and the practice time available.

### Step 2. Identify target mastery principles (Section 1)

1. List the complex end-of-course performances of a successful student.
2. Decompose each by asking, "What must students know or be able to do to achieve this?" Stop when every part fits the audience (1.4).
3. Tag each part **Component**, **Integration**, or **Application** (1.1). All three must appear.
4. Set the emphasis: more Component LOs for novices (1.4); more Integration and Application LOs for advanced students (1.5, 1.6).
5. Run a blind-spot scan (1.3): flag every skill assumed but not supplied by the prerequisites.
6. Flag each tool students must learn (1.5): give it its own early LO, or remove it.

### Step 3. Select Bloom's levels (Section 3)

1. Assign each part a target level and a knowledge type.
2. Set the balance of levels by course level (3.3).
3. Confirm that every higher-level part has lower-level support.

### Step 4. Draft the objectives (Section 2)

1. Write each LO with the template in 2.3.
2. Take the verb from the target level's list in 3.1. Prefer one main verb. Split an LO whose verbs sit at different levels, unless it is a deliberate Integration LO; tag that one by its highest level.
3. Add the conditions that matter and a criterion whenever one can be defined.
4. Append two tags: `Level / Knowledge type` and the mastery element.
5. Draft as many candidates as the calling instructions request.

### Step 5. Validate against the quality checklist

Test every LO. Rewrite and retest any failure.

| Test | Pass condition |
|---|---|
| Measurable | Observable action verb. A concrete assessment task can be named. A criterion is stated or can go in a rubric. |
| Student-centered | States what students do, not what the instructor covers or which activities occur. |
| Aligned | Traces to an end-of-course performance from Step 2. Assessment and practice at the same Bloom's level fit the available time. The assessment measures only the stated performance. |
| Appropriate level | Matches the course level and prerequisites. Grain size fits the audience. No hidden sub-skills. |

Then check the set: all three mastery elements present, levels rising, no higher-level LO without support. Return the tagged list to the user for approval.

### Worked example A: Introductory biology

- **Step 1.** Topic: cell biology. Audience: first-year students. Class size: 200. Prerequisites: high-school biology and chemistry. Duration: 10 weeks. Derived: introductory; mastery stages 1-2.
- **Step 2.** End performance: interpret a simple cell-biology experiment. Parts: name organelles and functions (Component); relate structure to function (Component); graph data (Component; the blind-spot scan showed the prerequisites do not guarantee it); connect data to a concept (Integration); find the variables and control in an unfamiliar experiment (Application).
- **Step 3.** Mainly Remember to Apply, plus one Analyze LO.
- **Step 4.** Drafts (prefix each with "Students will be able to"):
  1. "Given an unlabeled diagram of a eukaryotic cell, label eight organelles and state one function of each, with at most one error." `Remember / Factual`, Component
  2. "Explain in one paragraph how a mitochondrion's folded inner membrane supports energy production." `Understand / Conceptual`, Component
  3. "Given enzyme-activity data, construct a graph of reaction rate against temperature and determine the optimum temperature." `Apply / Procedural`, Integration
  4. "Given an unfamiliar experiment, break down its design into independent variable, dependent variable, and control, with all three correct." `Analyze / Conceptual`, Application
- **Step 5.** The first draft "Understand the scientific method" failed Measurable; LO 4 replaced it. The set passes: three mastery elements, levels rising from Remember to Analyze.

### Worked example B: Senior capstone design

- **Step 1.** Topic: engineering capstone design. Audience: final-year engineering students. Class size: 40. Prerequisites: the core engineering curriculum. Duration: two 10-week terms. Derived: advanced; mastery stage 3 for core analysis.
- **Step 2.** End performance: deliver a tested prototype that meets client requirements. The prerequisites supply core analysis, so do not re-teach it (1.4). New components: writing requirements, self-assessing teamwork. Integration: combine analysis, fabrication, and testing. Application: choose methods for an open-ended problem.
- **Step 3.** Mainly Analyze to Create.
- **Step 4.** Drafts:
  1. "Given a client problem statement, formulate at least five measurable requirements, each with a target value and a verification method." `Create / Procedural`, Component
  2. "Given three concept alternatives, assess them with a weighted decision matrix and justify the selected concept against the requirements." `Evaluate / Conceptual`, Application
  3. "As a team, design, build, and test a prototype that meets at least 80% of its requirements in documented tests." `Create / Procedural`, Integration
  4. "Compare predicted and measured prototype performance, and attribute each gap above 10% to a likely cause." `Analyze / Conceptual`, Application
  5. "At each milestone, assess one's own contribution against the team charter and justify one specific improvement." `Evaluate / Metacognitive`, Component
- **Step 5.** LO 3 combines three verbs as a deliberate Integration LO; its rubric must score how well design, build, and test fit together. The first draft "Apply engineering knowledge to a real project" failed Appropriate level (too broad) and Measurable (no criterion); LOs 2-4 replaced it.

## Appendix: Quick-Reference Cheat Sheet

**1. Context**

- ☐ Topic, audience, class size, prerequisites, and duration are present; otherwise stop and ask.
- ☐ Course level and mastery stage derived.

**2. Mastery**

- ☐ End-of-course performances listed and decomposed to the audience's grain size.
- ☐ Every part tagged Component, Integration, or Application; all three appear.
- ☐ Blind-spot scan done: no assumed skills, no undefined quality words.
- ☐ Each new tool has its own early LO or is removed.

**3. Bloom's**

- ☐ Every part has a level and a knowledge type.
- ☐ Introductory: mainly Remember, Understand, Apply. Advanced: mainly Analyze, Evaluate, Create.
- ☐ Levels run lower to higher; every higher-level LO has lower-level support.

**4. Draft**

- ☐ Template: `[Condition], students will be able to [action verb + object] [criterion].`
- ☐ Verb from the target level's list; no "understand" or similar.
- ☐ Each LO tagged `Level / Knowledge type` plus mastery element.

**5. Validate**

- ☐ Measurable: observable verb, nameable assessment task, criterion.
- ☐ Student-centered: student performance, not instructor coverage or activity.
- ☐ Aligned: traces to an end performance; assessable at the same level in the available time.
- ☐ Appropriate level: fits course level, prerequisites, and audience.
- ☐ Set check: three mastery elements, rising levels, no unsupported LO.
- ☐ Tagged list returned to the user for approval.

## References

1. Lovett, M. C., Bridges, M. W., DiPietro, M., Ambrose, S. A., & Norman, M. K. (2023). *How learning works: 8 research-based principles for smart teaching* (2nd ed.). Jossey-Bass. Chapter 5, "How Do Students Develop Mastery?" (pp. 106-129); Appendix G, "What Are Learning Objectives and How Can We Use Them?" (pp. 244-246).
2. Iowa State University, Center for Excellence in Learning and Teaching (CELT). (n.d.). *Bloom's taxonomy*. https://celt.iastate.edu/prepare-and-teach/design-your-course/blooms-taxonomy/ (accessed December 18, 2026).
3. Heer, R. (n.d.). *A model of learning objectives: Based on A taxonomy for learning, teaching, and assessing: A revision of Bloom's taxonomy of educational objectives* [Handout, file "Revised Blooms Handout.pdf"; linked from reference 2 as "New Revised Bloom's Taxonomy"]. CELT, Iowa State University. https://iastate.box.com/s/z0otio95lflaii1l2ro3h42kp8q6fdmm (accessed December 18, 2026). Licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0).
4. Iowa State University, CELT. (2026, July 22). *Using Bloom's to plan instruction: Verbs and outcomes based on Bloom's revised taxonomy* [Handout; linked from reference 2 as "Verbs and Outcomes to Plan Instruction"]. https://iastate.box.com/s/ay7k59zwd6tnkavuubwhjidb44qpyvr6 (accessed December 18, 2026). Licensed under Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0).
5. Anderson, L. W., & Krathwohl, D. R. (Eds.). (2001). *A taxonomy for learning, teaching, and assessing: A revision of Bloom's taxonomy of educational objectives* (Complete ed.). Longman. Not consulted directly; used as cited in references 3 and 4.
6. Mager, R. F. (1997). *Preparing instructional objectives: A critical tool in the development of effective instruction* (3rd ed.). Center for Effective Performance. Not consulted directly; the three components follow the summary "Techniques and Methods of Performance Objectives," https://mason.gmu.edu/~ndabbagh/cehdclass/Resources/IDKB/objective_formats.htm (accessed December 18, 2026).

**Source map**

- Section 1: reference 1, Chapter 5. The statistics scenario in 1.4 reports a study described there. All other scenarios are original illustrations of the chapter's findings.
- Section 2: reference 1, Appendix G (2.1, 2.2); reference 6 (2.3). The weak and strong objectives in 2.4 are original.
- Section 3: references 2, 3, and 4. Level definitions, knowledge types, and verb lists are adapted from references 3 and 4, which remain under their Creative Commons licenses. Sample objectives are original.
- Section 4 and the Appendix: a synthesis of Sections 1-3. Both worked examples are original.
