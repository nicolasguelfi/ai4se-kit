# Test Strategy and the Test Pyramid: the Fuel Alert

About 45 minutes. Parts 1 to 3 in pairs, without an agent; Part 4 together; Part 5 with the agent, in a throwaway project.

| Part | Time | Format |
|---|---|---|
| 1 — Criticise the requirements | 10 min | pairs, no agent |
| 2 — Separate the rule from the display, then complete | 10 min | pairs |
| 3 — Place the tests in the pyramid | 15 min | pairs |
| 4 — Debrief | 5 min | whole group |
| 5 — Compare with the agent | 5-10 min | demo or pairs |

---

## Part 1 — Criticise the requirements

> **Find at least 4 problems in these requirements before giving them to an agent.**
>
> **REQ-A** Given exactly 99 fuel expenses in the last 12 months, When I create a new fuel expense, Then the total turns red.
> **REQ-B** Given exactly between 50 and 99 fuel expenses in the last 12 months, When I create a new fuel expense, Then the total turns orange.
> **REQ-C** Given exactly between 0 and 49 fuel expenses in the last 12 months, When I create a new fuel expense, Then the total turns green.

**Answers — 9 problems:**
1. Overlap: 99 is in REQ-A (red) and in REQ-B (orange).
2. "Exactly between" contradicts itself: one exact value, or a range?
3. Before or after? 49 existing + 1 new = 50: green (counted before) or orange (counted after)?
4. Gap: nothing says what happens with 100 or more existing expenses.
5. "Last 12 months": from the same date one year earlier, or 365 days? And 29 February?
6. "The total": the fuel total, or the total of all expenses?
7. Only creation is covered: what about deleting an expense, or changing its category?
8. Colour is the only signal: a colour-blind user sees nothing.
9. Structure: this is one feature, so one requirement with several scenarios, not three requirements.

**Takeaway:** an agent given these three requirements writes tests that faithfully check a wrong rule. Test quality starts in the requirements.

---

## Part 2 — Separate the rule from the display, then complete

> **Your colour requirement mixes two things: a business rule (how worried should we be?) and a display choice (which colour?). Split them, then read the added requirements.**

**REQ-012 — Fuel alert level (business rule)**
N = number of fuel expenses in the last 12 months (REQ-013), counted **after** the change is saved.
N ≤ 49 → level **Low** · 50 ≤ N ≤ 99 → level **Watch** · N ≥ 100 → level **High**.
- S1 Given 48 fuel expenses, When I create a fuel expense, Then the level is Low (N = 49)
- S2 Given 49 fuel expenses, When I create a fuel expense, Then the level is Watch (N = 50)
- S3 Given 98 fuel expenses, When I create a fuel expense, Then the level is Watch (N = 99)
- S4 Given 99 fuel expenses, When I create a fuel expense, Then the level is High (N = 100)

**REQ-018 — Fuel alert display (user interface)**
The fuel total on the dashboard shows the level in colour **and** in words: Low = green + "Low", Watch = orange + "Watch", High = red + "High". Colour is never the only signal.
- S1 Given the level is High, When the dashboard is shown, Then the fuel total is red and shows "High"

**REQ-013 — The last 12 months**
An expense counts if its date is **after** the same calendar date one year earlier, up to today included. When that date does not exist (today is 29 February), the same date one year earlier is 28 February. The period is therefore 365 days long, or 366 when it contains a 29 February.
- S1 (normal year) Today is 15 June 2027. Given 48 fuel expenses dated after 15 June 2026 and 1 dated 15 June 2026, When I create a fuel expense dated today, Then the level is Low (N = 49: 15 June 2026 does not count)
- S2 (366-day period) Today is 15 June 2028. Given 48 fuel expenses dated after 16 June 2027 and 1 dated 16 June 2027, When I create a fuel expense dated today, Then the level is Watch (N = 50: 16 June 2027 counts, because the period contains 29 February 2028)
- S3 (today is 29 February) Today is 29 February 2028. Given 48 fuel expenses dated after 1 March 2027 and 1 dated 1 March 2027, When I create a fuel expense dated today, Then the level is Watch (N = 50: 1 March 2027 is after 28 February 2027)

**REQ-014 — Only fuel expenses count**
- S1 Given 99 fuel expenses and 500 food expenses (level Watch), When I create a food expense, Then the level stays Watch

**REQ-015 — Deleting and re-categorising**
- S1 Given 100 fuel expenses (level High), When I delete one, Then the level is Watch
- S2 Given 50 fuel expenses (level Watch), When I change one from fuel to food, Then the level is Low

**REQ-016 — After reopening the app**
- S1 Given 100 fuel expenses saved, When I close and reopen the app, Then the level is High from the start

**Discussion points:**
- Splitting REQ-012 and REQ-018 is the key: the rule (levels) is tested without a screen; the display (colour + word) is checked on the screen. The split almost gives the pyramid by itself.
- Requirements are usually classified as functional or non-functional (accessibility is a usability quality). Inside a functional requirement, nothing forces you to separate the business rule from its presentation: you have to do it yourself, or it only happens at design time.
- REQ-013 S2 and S3 each catch a naive implementation: "always 365 days" fails S2, "1 March one year earlier" fails S3. A requirement that does not decide the 29 February case leaves the agent to decide it alone, in the code.

---

## Part 3 — Place the tests in the pyramid

> **For each constraint, say which level of the pyramid it changes (unit, integration, end-to-end) and why.**
>
> **C1** Every level threshold is checked by a unit test on a function that takes a number. No expense data is needed for it.
> **C2** No test depends on the real date: the code receives "today" as a parameter. The dates of REQ-013 are tested at unit level.
> **C3** All test data comes from one seeded generator, `makeExpenses({category, count, dates, seed})`. Tests share the generator, never a dataset.
> **C4** End-to-end tests never create their data through the user interface: they write it directly into storage before opening the page.
> **C5** At most 3 end-to-end tests for this feature.
> **C6** Storage is tested for real at integration level: create, delete, change category, reopen.
> **C7** You specify one synthetic dataset yourself and the agent generates it: 2,000 expenses over the last 24 months, 30 % fuel, amounts from 0.01 to 500, some dates on 29 February and on the 12-month limits, fixed seed. It is declared in the Test Data table of the strategy.

**Answers:**
- **C1 and C3 are independent.** C3 says how to make expenses; C1 says where to check the rule. `alertLevel(49)` takes a number: no expense, no generator, a few milliseconds. The same 5 thresholds checked end-to-end, even with a generator, each need: generate, write to storage, open a browser, read a colour. That takes seconds, fails for reasons unrelated to the rule, and when it fails you cannot tell whether the rule, the storage or the display is wrong.
- **C1 and C4 work together.** C1 reduces the number of end-to-end tests (the thresholds move down to unit tests); C4 makes the remaining ones feasible: the "99 → 100" test writes 99 expenses into storage, opens the page and clicks "add" once. Without C4: 99 clicks before the test even starts.
- **C3 is how tests reuse data.** Share the generator, with a fixed seed, not the data: a common dataset that each test adds to makes tests depend on their order, and one failure hides others.
- **C7** changes the integration level (and gives a realistic demo): 2,000 mixed expenses, with dates on the tricky limits, check that counting stays right on a realistic volume with the real storage. The test compares the level shown with the level computed from the generator's own list. It does not replace the small data of unit tests: a threshold test needs a number, not 2,000 expenses. If you do not specify the dataset, the agent invents one that may not look like your domain.
- **C2** avoids the test that fails once a year. It is also a design decision (an injected clock) imposed by a testing need.

---

## Part 4 — Debrief: the expected pyramid

| Level | Tests | Requirements |
|---|---|---|
| Unit (about 12, 60 %) | `alertLevel` at 0, 49, 50, 99, 100 (5) · level → colour + word (3) · REQ-013 S1, S2, S3 (3) · fuel-only filter (1) | REQ-012, 013, 014, 018 |
| Integration (about 5, 25 %) | create, delete, change category, reopen, with the real storage · the 2,000-expense dataset (C7) | REQ-013, 014, 015, 016 |
| End-to-end (3, 15 %) | 99 → 100: red + "High" with a screenshot · delete: red → orange · reopen: red | REQ-012 S4, 015 S1, 016, 018 |

Questions for the group:
1. What if the 5 thresholds were tested only end-to-end?
2. Why not share one dataset of 99 expenses that each test adds to?
3. Which requirement imposed a design decision? (REQ-013 → injected clock; C1 → pure function)
4. Where was the user interface in the original requirements, and what did separating it change?

---

## Part 5 — Compare with the agent (throwaway project)

1. Give the requirements to the agent in plain language:

   > Here are new requirements for this sprint: (paste REQ-012 to REQ-018). Please record them in the requirements.

   (You can also type `/gse-reqs` directly.)

   Then ask for the test strategy **without** constraints:

   > Please define the test strategy for these requirements.

   (You can also type `/gse-tests --strategy` directly.)

   Read the strategy: which levels, which data, a generator or not?

2. Ask again, with the constraints:

   > Please redo the test strategy for REQ-012 to REQ-018 with these constraints: check every level threshold and every date of REQ-013 with unit tests on pure functions, with "today" passed as a parameter; write one seeded generator makeExpenses(category, count, dates, seed) used by every level; in end-to-end tests, write data directly into storage; at most 3 end-to-end tests; record the generator in the Test Data table. Also generate this synthetic dataset I specify, for the integration tests and the demo: 2,000 expenses over the last 24 months, 30 % fuel, amounts from 0.01 to 500, some dates on 29 February and on the 12-month limits, fixed seed; record it in the Test Data table too.

   (You can also type `/gse-tests --strategy` directly, then give the constraints.)

3. Compare both strategies with the group's pyramid.

Where to look in the project:
- requirements: `docs/sprints/sprint-NN/reqs.md`;
- test strategy and test specifications (TST-): `docs/sprints/sprint-NN/test-strategy.md`, with the generator in its `## Test Data` section;
- results: `docs/sprints/sprint-NN/test-reports/`.

**A new requirement comes up while you define the tests?** Tell the agent:

> This is a new requirement: … Please record it in the requirements first, then update the test strategy.

(You can also type `/gse-reqs` directly, then `/gse-tests --strategy`.)
