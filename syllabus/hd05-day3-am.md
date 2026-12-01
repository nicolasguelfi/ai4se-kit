# HD05 — Day 3 morning: software engineering concepts, requirements, qualities, verification

*AI for Software Engineering (AI4SE), edition 2 — Thursday 3 December 2026, 09:00-12:30.*
*Content licensed CC BY 4.0. Slide deck: "GSE-One — Generative SE Methods", day 3 morning.*

This morning is theory: four cycles. Each ends with one slide, *How GSE-One solves it* — a concept, not a demo. You use GSE-One for the first time this afternoon (hd06).

This morning is without laptops. The tutor update, the starter's last fix and your first push to GitHub open the 13:30 practice session (hd06).

| Time | Min | Sequence (section of this sheet) |
|---|--:|---|
| 09:00 | 5 | Welcome: recall of days 1-2 |
| 09:05 | 75 | Software engineering concepts, defining your GenSEM (theory 61, GSE-One 14) |
| 10:20 | 40 | Requirements elicitation (theory 35, GSE-One 5) |
| 11:00 | 15 | Break |
| 11:15 | 45 | Non-functional requirements (theory 40, GSE-One 5) |
| 12:00 | 30 | Verification and validation (theory 25, GSE-One 5) |
| 12:30 | 60 | Lunch |

## Learning goals

At the end of this half-day you can:

1. Say why a method matters more, not less, with a coding agent, and name what a GenSEM must define.
2. Choose an elicitation technique for a situation, and write a functional requirement as a user story, with Given / When / Then acceptance criteria.
3. Turn a vague quality wish into a measurable non-functional requirement.
4. Tell verification from validation, pick test levels, and design test cases from equivalence classes and boundaries.
5. Explain, for each of these four topics, which solution GSE-One chose.

## Welcome: recall of days 1-2

### Key ideas

Days 1-2 were done by hand: you vibe coded FreeSelfApp, then engineered CalcApp v0.1 with a written plan, tests first, one branch per task, an AI review you triaged, and a tagged delivery. It worked — at a cost: re-explaining the project to the agent, keeping the plan up to date, remembering every check, and no trace of your decisions. Today asks why a method helps, then gives you one that carries this discipline for you.

## Software engineering concepts, defining your GenSEM

### Key ideas

**The centre of gravity moves.** With an agent, writing code becomes cheap; deciding *what* to build, checking it and keeping it maintainable become the work. The developer moves from implementer to orchestrator.

**Evidence, not impressions.** Controlled studies report large speed-ups on small, well-defined tasks, while a randomised study of experienced developers on their own projects measured them 19 % *slower* with early-2025 AI tools — and they believed they were faster. Gains depend on the process around the tool, not on the tool alone.

**Risks that motivate a method**: insecure or hallucinated code, technical debt, loss of understanding, and no trace of why the code is the way it is.

**The landscape.** Several generative software engineering methods exist (AgileGen, Agentic DevOps, SE 3.0, V-Bounce, Promptware engineering…). None is complete; they answer the same questions.

**What a GenSEM must define:**

| Ingredient | The question it answers |
|---|---|
| Lifecycle | the activities and their order, from the idea to delivery, then learning |
| Artefacts | what is written down: requirements, plan, design, tests, decisions |
| Roles | what the human decides, what the agent may do alone |
| Decision rules | which decisions need a human, with which information |
| Quality gates | the checks before moving on: tests, review, evidence |
| Learning | how lessons of one cycle improve the next |

Your own GenSEM can be small. It cannot be implicit.

### How GSE-One solves it (concept only)

*The problem:* without an explicit method, every session reinvents the lifecycle, and the agent decides what you forgot to decide.

- 16 principles, among them: artefacts are everything, the human in the loop, risk classification, agent fallibility.
- One lifecycle per sprint: collect → assess → plan → requirements → design → preview → tests → production → review → fix → delivery → capitalisation.
- Three modes sized to the project: **Full**, **Lightweight**, **Micro**; this week, Full for CalcApp and for your mini-project.
- Gates where you decide, with a 3-question grid: *Do I understand what is proposed? What do I lose if it is wrong? Would I have chosen differently?*
  - **What you see:** GSE-One shows the options, one marked *(recommended)*, with their consequences.
  - **What you do:** read them with the 3 questions. At least once per activity, change a proposal or choose another option. Then ask opencode to note your answers in the [tracking sheet](tracking-sheet.md): GSE-One logs the decision, the sheet keeps your reasons. Taking the recommended option without reading is not a decision.
  - **What GSE-One does by itself:** it counts the recommended options you accept as they are. After 3 in a row (beginner profile), it stops and shows a « Critical checkpoint »: your 3 most important recent decisions, and whether you want to revisit one. Changing a proposal, asking « why? » or choosing *Discuss* resets the count.

### Links

GSE-One: `~/ai4se/gensem/gse-one-spec.md § 1.4 — Design Philosophy`; `§ 2 — Core Principles`; `§ 3.10 — Commands by Lifecycle Phase`. Glossary: GenSEM, lifecycle, Gate, mode, principle.

## Requirements elicitation

### Key ideas

**Why it matters.** Finding and fixing a software problem after delivery is often 100 times more expensive than during requirements and design — closer to 5 times for small, non-critical systems (Boehm & Basili, 2001). With an agent, code is cheap, but a wrong requirement is still expensive: the agent builds it fast, and well.

**A good requirement** (ISO/IEC/IEEE 29148) is, among other things, *unambiguous* ("the list of 1,000 expenses shows in under 200 ms", not "the list loads quickly"), *verifiable*, *singular* (one need per requirement) and *necessary* (traceable to someone who needs it).

**Who to ask.**

| Stakeholder | What they bring |
|---|---|
| Each kind of user | Their daily tasks |
| The customer | Pays: cost and deadlines |
| Operations, support | Logs, backups, deployment |
| Regulators | The law: data, accessibility |

A requirement nobody can trace to a stakeholder is a guess.

**Where to look.**

| Source | What you find there |
|---|---|
| Current process | The user's spreadsheet, forms |
| Existing systems | Old screens and database |
| Support tickets | Real problems, users' words |
| Competing products | What users expect, and dislike |

Requirements also hide in what already exists.

**Techniques** (Zowghi & Coulin, 2005) — combine several:

| Technique | Best for | Watch out |
|---|---|---|
| Interview | goals, context, the "why" | people say what they think they do |
| Observation | the real work, tacit habits | slow; being watched changes behaviour |
| Workshop | conflicts between stakeholders | the loudest voice wins |
| Questionnaire | many users, simple facts | no follow-up question |
| Walk-through | concrete steps, exceptions | misses the rare cases |
| Prototype | "I'll know it when I see it" | the mock-up becomes the product |

**User story** — the sentence of a functional requirement (in GSE-One: Actor, the function, Rationale): *As a person on a budget, I want to see my monthly total by category, so that I know where my money goes.* Check it with INVEST: Independent, Negotiable, Valuable, Estimable, Small, Testable (Wake, 2003).

**Acceptance criteria** in Given / When / Then form (North, 2006) — one acceptance test checks each acceptance criterion:

```gherkin
Scenario: monthly total of one category
  Given expenses of 12.50 and 7.50 in "Food" in March
    And an expense of 30.00 in "Transport" in March
  When I open the March summary
  Then the "Food" total is 20.00
    And the "Transport" total is 30.00
```

**Ambiguity hides decisions**: "monthly" (calendar month or last 30 days?), "category" (fixed list or free text?), "amount" (currency, refunds, decimals?), "delete" (for ever or recoverable?). If you do not decide, the agent decides — silently.

**Eliciting with an AI: it helps.**

| It helps | What you do |
|---|---|
| Asks the questions you forgot | « Before writing anything, ask me the questions you need. » |
| Drafts requirements and acceptance criteria | Read and correct the draft; never accept it as is. |
| Spots ambiguous words | « List the words of this requirement that could be read two ways. » |

**Eliciting with an AI: watch out.**

| Watch out | What you do |
|---|---|
| Invents requirements nobody asked for | Keep only the requirements a stakeholder stated. |
| Fills gaps with generic answers | Give it what is specific to your project. |
| Agrees with you too easily | « Criticise these requirements: what is missing or wrong? » |

Research on generative AI in requirements engineering is young: most studies are early-stage (Cheng et al., 2026).

### How GSE-One solves it (concept only)

*The problem:* requirements left implicit are decided by the agent, and nobody can check them later.

- `/gse-reqs` starts with a conversation in plain language, before any formal writing.
- Each requirement gets an identifier (REQ-…) and testable acceptance criteria (Given / When / Then).
- Every requirement is linked to the tasks and tests that cover it: that link is traceability.
- The requirements are validated at a Gate before design starts.

### Links

GSE-One: `§ 3.6 — Engineering` (`/gse-reqs`); `§ 1.2 — Agile Software Engineering Foundations` (user stories, acceptance criteria). Glossary: stakeholder, elicitation, user story, acceptance criterion, traceability.

## Non-functional requirements

### Key ideas

**Functional vs non-functional.** A functional requirement says *what* the system does ("add an expense"); a non-functional one says *how well* ("saved even if the browser closes", "the monthly total shows in under 200 ms for 1,000 expenses"). If a functional requirement is not specified, the function is not built: one feature is absent, and it shows. If a non-functional requirement is not specified, no quality level is required or checked: every function may be slow, unsafe or unusable, and no test fails. The line is not always sharp (Glinz, 2007). Users rarely state qualities: you have to ask.

**A checklist of qualities**: ISO/IEC 25010:2023 lists nine product quality characteristics — functional suitability, performance efficiency, compatibility, interaction capability (learnable, inclusive), reliability, security, maintainability, flexibility, safety.

**Make it measurable** (Gilb's Planguage). "The summary is fast" becomes: *Metric* — seconds from a click on "Summary" to the totals shown; *Target* — under 0.2 s; *Measurement* — an automated test with 1,000 stored expenses on the course laptop; *Tolerable* — under 1 s, beyond that it is a defect.

**Find the Metric and Target** (Bass, Clements & Kazman). Describe what happens: a user closes the browser while adding an expense, in normal use, with no network; on reopening, every confirmed expense is there. Then: *Metric* — confirmed expenses lost; *Target* — 0; *Measurement* — 100 browser closings. Qualities shape the architecture: decide them before the design.

**Qualities conflict**: security ↔ usability (one more login step), performance ↔ maintainability (a clever cache), flexibility ↔ simplicity ("any currency" costs a week, "euros only" costs nothing). A trade-off is a decision: write it down, with its reason.

**What the agent forgets.**

| | You do not ask for the quality | You ask for the quality |
|---|---|---|
| What the agent does | Code that works on the demo; security left to chance | Relevant non-functional requirements |
| Evidence | 45 % of code samples had a known security flaw — no security instruction (Veracode, 2025) | Experts rated them valid and applicable: 4.6 out of 5 on average (Almonte et al., 2025) |

So ask for each quality, with a metric and a target: `/gse-reqs` ends with a quality checklist.

### How GSE-One solves it (concept only)

*The problem:* qualities nobody asked for are not built, and not tested.

- `/gse-reqs` asks for the qualities too, and writes them as requirements with a measure.
- It ends with a checklist inspired by ISO 25010: are the qualities complete and measurable?
- `/gse-design` records each design decision with its reason and the qualities it serves.
- The review checks them again: performance, security, accessibility.

### Links

GSE-One: `§ 3.6 — Engineering` (`/gse-reqs`, `/gse-design`); `§ 11 — Decision Journal`. Glossary: FR / NFR, acceptance criterion (Metric / Target / Measurement), trade-off.

## Verification and validation

### Key ideas

**Two different questions** (Boehm, 1984). *Verification*: am I building the product right? — against the design: unit and integration tests, review. *Validation*: am I building the right product? — against the user's need: acceptance tests, demos. 90 % coverage of a feature nobody needs is verified, not validated.

**Each level has its tests**: requirements ↔ acceptance tests (the user's examples pass); design ↔ integration tests (the parts work together); code ↔ unit tests (each function does what it says). Design the test when you write the specification, not after the code.

**The test pyramid** (Cohn, 2009): many unit tests (fast, precise, cheap), some integration tests, few end-to-end tests (slow, fragile, close to the user). A shape to adapt, not a law: a web front-end needs some end-to-end tests.

**Which cases to test?** Equivalence classes and boundaries (Myers). For "the amount of an expense is a positive number": −5 and 0 (invalid, error shown), 0.01 (boundary, accepted), 25.50 (valid, shown as €25.50), "abc" (invalid, error shown).

**Static and dynamic.** Static verification reads: review of requirements and design, code review (day 2), lint and type checks (day 4). Dynamic verification runs: tests, performance measures, a demo to the user. Review finds what tests cannot run into; tests find what readers miss.

**Who says what is correct?** A test needs an *oracle*, the expected result (Barr et al., 2015). If the agent reads its own code to write the test, the test copies the bug. Take expected results from the requirements, write or read the test before the code (red, then green), and check that a test can fail (the mutant trick of day 2).

### How GSE-One solves it (concept only)

*The problem:* tests written after the code, by the same agent, check what was built — not what was asked.

- `/gse-tests` derives a test strategy from the requirements first: verification and validation, level by level.
- Validation tests trace to the requirements, verification tests to the design.
- `/gse-produce` writes each code task's acceptance (validation) test first and runs it red before the code: the requirement, not the code, decides what is checked.
- Test runs leave evidence; delivery is blocked while a requirement's tests have not passed.
- `/gse-review` is the static side: several read-only reviewers launched together, all their reports awaited, findings ranked HIGH / MEDIUM / LOW.

*Tomorrow morning: exercise « Test Strategy, Production, Review » (hd07).*

### Links

GSE-One: `§ 6 — Testing Strategy` (`§ 6.1 — Test Strategy Framework`, `§ 6.3 — Test Execution and Evidence`); `§ 9.3.1 — Test-Specific Guardrails`. Glossary: verification, validation, test level, test pyramid, equivalence class, boundary value, oracle.

## References

Barr, Harman, McMinn, Shahbaz, Yoo (2015), *The Oracle Problem in Software Testing: A Survey*, IEEE TSE 41(5). · Bass, Clements, Kazman (2021), *Software Architecture in Practice*, 4th ed. · Boehm (1984), *Verifying and Validating Software Requirements and Design Specifications*, IEEE Software 1(1). · Boehm, Basili (2001), *Software Defect Reduction Top 10 List*, IEEE Computer 34(1). · Cheng et al. (2026), *Generative AI for Requirements Engineering: A Systematic Literature Review*, Software: Practice and Experience 56(2). · Cohn (2009), *Succeeding with Agile*. · Gilb (2005), *Competitive Engineering*. · Glinz (2007), *On Non-Functional Requirements*, RE'07. · ISO/IEC 25010:2023. · ISO/IEC/IEEE 29148:2018. · Almonte, Boominathan, Nascimento (2025), *Automated Non-Functional Requirements Generation in Software Engineering with Large Language Models: A Comparative Study*, arXiv:2503.15248. · Myers, Sandler, Badgett (2011), *The Art of Software Testing*, 3rd ed. · North (2006), *Introducing BDD*. · Veracode (2025), *GenAI Code Security Report*. · Wake (2003), *INVEST in Good Stories*. · Zowghi, Coulin (2005), *Requirements Elicitation: A Survey of Techniques, Approaches, and Tools*.
