# GSE-One — Say It, Don't Type It

Write the sentence to the agent: the orchestrator picks the command and its options for you. You can also type the command directly.

| Command | What you say to the agent |
|---|---|
| `/gse-assess` | "What is missing between my project and its goals?" |
| `/gse-assess --external` | "Does the external source fit my project?" |
| `/gse-assess --report` | "Write a report of what is missing." |
| `/gse-assess --sprint` | "What is missing in the current sprint only?" |
| `/gse-audit` | "Check that the project still follows the method." |
| `/gse-audit --fix` | "Check the project and fix the small safe problems yourself." |
| `/gse-audit --no-fix` | "Check the project, just a report, change nothing." |
| `/gse-audit --quick` | "Do a quick check of the project." |
| `/gse-backlog` | "Show me the backlog." |
| `/gse-backlog --type …` | "Show me only the backlog items of type …" |
| `/gse-backlog add …` | "Add this idea to the backlog for later: …" |
| `/gse-backlog pool` | "Show me only the ideas not yet planned." |
| `/gse-backlog sprint` | "Show me only what is in the current sprint." |
| `/gse-backlog sync` | "Synchronise the backlog with the GitHub issues." |
| `/gse-collect` | "What does this project already contain?" |
| `/gse-collect --sources` | "Which external sources have we registered?" |
| `/gse-collect <path or url>` | "Look at this folder / repository as a source for my project: …" |
| `/gse-compound` | "What did we learn from this sprint?" |
| `/gse-compound --axis competencies` | "What did I learn, and what should I learn next?" |
| `/gse-compound --axis methodology` | "What did we learn about the method itself?" |
| `/gse-compound --axis project` | "What did we learn about the project only?" |
| `/gse-compound --learn` | "Propose what I should study, from what you saw in this sprint." |
| `/gse-deliver` | "Deliver the finished tasks of this sprint." |
| `/gse-deliver --dry-run` | "Show me how you would deliver, without changing anything." |
| `/gse-deliver --skip-cleanup` | "Deliver, but keep the task branches and folders." |
| `/gse-deliver --skip-tag` | "Deliver, but don't create a version tag." |
| `/gse-deploy` | "Put my app online." |
| `/gse-deploy --destroy` | "Take my app and its server offline, with all their data." (asks twice) |
| `/gse-deploy --logs` | "My app does not start: show me its logs." |
| `/gse-deploy --logs --lines 300` | "Show me more of the logs, the last 300 lines." |
| `/gse-deploy --redeploy` | "Rebuild and redeploy my app." |
| `/gse-deploy --registrar …` | "How do I set the DNS with my registrar …?" |
| `/gse-deploy --status` | "Is my app online? Show me its address and health." |
| `/gse-design` | "Let's design how to build this sprint." |
| `/gse-design --decision …` | "I need to decide this now: … What are the options and their consequences?" |
| `/gse-design --interfaces` | "Define how these components talk to each other." |
| `/gse-design --show` | "Show me the design, without changing it." |
| `/gse-design --validate` | "Check the design: anything missing or inconsistent?" |
| `/gse-fix` | "Fix the problems the review found." |
| `/gse-fix --dry-run` | "Show me how you would fix them, without changing anything." |
| `/gse-fix --finding RVW-…` | "Fix this finding only: RVW-…" |
| `/gse-fix --severity HIGH` | "Fix only the serious findings." |
| `/gse-fix --task TASK-…` | "Fix the findings of this task: TASK-…" |
| `/gse-go` | "Let's start working with GSE-One on this project." / "What should we do next?" |
| `/gse-go --adopt` | "This project was not created with GSE-One: bring it under GSE-One without changing my code." |
| `/gse-go --status` | "Where is the project now? Don't start anything." |
| `/gse-health` | "How healthy is the project?" |
| `/gse-health --alerts-only` | "Show me only the health risks." |
| `/gse-health --dimension …` | "Explain this health score: …" |
| `/gse-health --trend` | "How has the project's health changed across sprints?" |
| `/gse-hug` | "Let's set up my profile: ask me how I like to work." |
| `/gse-hug --show` | "Show me what GSE-One knows about me." |
| `/gse-hug --team` | "Several people work on this project: switch to team mode." |
| `/gse-hug --update` | "My way of working changed: update my profile." |
| `/gse-integrate` | "Apply the lessons we just captured." |
| `/gse-integrate --axis project, methodology or competencies` | "Apply the project lessons only." / "…the method lessons only." / "…my learning lessons only." |
| `/gse-integrate --dry-run` | "Show me how you would apply the lessons, without changing anything." |
| `/gse-learn --deep …` | "Explain … in depth." |
| `/gse-learn --notes` | "Show me my learning notes." |
| `/gse-learn --notes --recent` | "Show me the notes of this sprint." |
| `/gse-learn --notes …` | "Show me my note on …" |
| `/gse-learn --quick …` | "Explain … in five minutes." |
| `/gse-learn --roadmap` | "What have I learned, and what should I learn next?" |
| `/gse-learn …` | "Explain … to me." |
| `/gse-pause` | "I'm stopping for today: save where we are." |
| `/gse-pause --no-commit` | "Save where we are, but don't commit anything." |
| `/gse-pause --note "…"` | "Save where we are, with this note for next time: …" |
| `/gse-plan` | "Let's plan the work." |
| `/gse-plan --strategic` | "Open the next sprint: choose its tasks from the backlog." / "The sprint is delivered: start the next sprint now." (after a delivery, a new requirement or task first offers this) |
| `/gse-plan --tactical` | "This task is taking longer than planned / priorities changed: adjust the sprint." |
| `/gse-preview` | "Show me what we are going to build before building it." |
| `/gse-preview --compare` | "Compare the imported element with what we have." |
| `/gse-preview --type ui, api, arch or data` | "Show me only the screens / the API / the architecture / the data…" |
| `/gse-preview TASK-…` | "Show me what this task will look like: TASK-…" |
| `/gse-produce` | "Build the next task of the sprint." |
| `/gse-produce --all` | "Build all the remaining tasks, one after the other." |
| `/gse-produce --dry-run` | "Show me what you would build, without building it." |
| `/gse-produce --skip-tests` | "Build it without running the tests afterwards." (asks for confirmation, recorded as a decision) |
| `/gse-produce --task TASK-…` | "Build this task: TASK-…" |
| `/gse-reqs` | "Let's define what the next version should do." / "Requirement REQ-… must change: …" (it proposes to modify or replace it; a replaced requirement is retired, never deleted) |
| `/gse-reqs --elicit` | "I'm not sure yet what I want: let's just talk about my needs first." |
| `/gse-reqs --fr` | "Let's focus on what the app must do (the features)." |
| `/gse-reqs --nfr` | "Let's focus on qualities: speed, security, accessibility…" |
| `/gse-reqs --show` | "Show me the requirements, without changing them." |
| `/gse-reqs --validate` | "Check my requirements: anything vague, contradictory or duplicated?" |
| `/gse-resume` | "Let's continue where I stopped." |
| `/gse-resume --checkpoint …` | "Continue from that stopping point: …" |
| `/gse-resume --list` | "Show me the saved stopping points." |
| `/gse-review` | "Review what this sprint changed." |
| `/gse-review --devil-only` | "Challenge my work: play the devil's advocate only." |
| `/gse-review --severity HIGH` | "Show me only the serious review findings." |
| `/gse-review --standard-only` | "Do the standard review, without the devil's advocate." |
| `/gse-review --task TASK-…` | "Review this task only: TASK-…" |
| `/gse-status` | "Where is the project?" / "Does every requirement still have its test?" (the last alignment report) |
| `/gse-status --branches` | "Show me the branches." |
| `/gse-status --compact` | "Where are we, in one line?" |
| `/gse-status --decisions` | "Which decisions did you take, and why?" |
| `/gse-status --worktrees` | "Show me the task folders (worktrees)." |
| `/gse-task --complexity N …` | "Do this; I estimate it at N points." |
| `/gse-task --no-review …` | "Do this trivial change, no review needed: …" |
| `/gse-task --quick …` | "Make this small fix quickly: …" |
| `/gse-task --spike …` | "Before building, try out this library / idea in a small experiment: …" |
| `/gse-task --type … …` | "Do this, it is a … (code, doc, config…) task." |
| `/gse-task …` | "Do this small piece of work: …" |
| `/gse-tests` | "Where are we with the tests? What should I do next?" |
| `/gse-tests --coverage` | "Which part of the code do the tests cover?" |
| `/gse-tests --deep-review` | "Review both the strategy and the test specifications, thoroughly." |
| `/gse-tests --evidence` | "Gather the test evidence of this sprint." |
| `/gse-tests --review-specs` | "Have the test specifications reviewed." |
| `/gse-tests --review-strategy` | "Have the test strategy reviewed." |
| `/gse-tests --run` | "Run all the tests." |
| `/gse-tests --run --level …` | "Run only the unit / integration / end-to-end tests." |
| `/gse-tests --run TST-…` | "Run this test only: TST-…" |
| `/gse-tests --setup` | "Set up the test tools for this project." |
| `/gse-tests --strategy` | "Define the test strategy for these requirements." |
| `/gse-tests --visual` | "Check the screens with screenshot tests." |

## Options you do not need to use

| Command | Why |
|---|---|
| `--help` | Works with every command. You can also ask: "How do I use …?" |
| `/gse-audit --auto` | Called by the orchestrator itself (process drift, or every 3 sprints). The requirements ↔ tests check does not wait: in Full mode it runs at each sprint end, in `/gse-compound`. |
| `/gse-deploy --silent` | Scripts and CI: skips the first-time orientation. |
| `/gse-deploy --training-init` | Trainer: generates the course file `.env.training`. |
| `/gse-deploy --training-reap` | Trainer: deletes the learners' apps after the course. |

## Calling the specialised agents

GSE-One has specialised agents: a devil's advocate, reviewers (requirements, architecture, code, security, tests, user experience), a deployment operator and a coach. **You do not call them yourself: the activity that needs them calls them**, gives them the right context and records what they find.

You *can* call one directly (in opencode, mention it: `@devil-advocate challenge my last commit`), but its answer then stays in the conversation:

- nothing is written in `review.md`: its findings get no `RVW-` number and no severity;
- a serious finding does not stop the delivery, the project health does not see it, and `/gse-fix` cannot fix it;
- reviewers may only read: they change nothing.

Calling an agent directly is fine to ask an expert a question. To apply the method, write your intention instead:

| Command | Agent it calls | What you say to the agent |
|---|---|---|
| `/gse-deploy` | deploy-operator | "Put my app online." |
| `/gse-design --decision …` | architect | "I need to decide this now: … What are the options and their consequences?" |
| `/gse-reqs --validate` | requirements-analyst | "Check my requirements: anything vague, contradictory or duplicated?" |
| `/gse-review` | all reviewers, then devil-advocate | "Review what this sprint changed." |
| `/gse-review --devil-only` | devil-advocate | "Challenge my work: play the devil's advocate only." Short sprints: two sprints out of three, the full review every third (FAQ 20). |
| `/gse-review --task TASK-…` | all reviewers, on one task | "Review this task only: TASK-…" |
| `/gse-tests --review-specs` | test-strategist | "Have the test specifications reviewed." |
| `/gse-tests --review-strategy` | test-strategist | "Have the test strategy reviewed." |

The coach is called by GSE-One itself at the right moments; the guardrail rules are applied automatically and are never called.

## Your own test data

You can describe the test data you want and let the agent generate it. Say it when you ask for the test strategy: the dataset is recorded in the Test Data table of `docs/sprints/sprint-NN/test-strategy.md`, so every test level can use it. Give the volume, the categories, the period, the tricky cases and a fixed seed (the same data on every run).

| Command | What you say to the agent |
|---|---|
| `/gse-tests --strategy` | "Define the test strategy, and generate this test dataset I specify: 2,000 expenses over the last 24 months, 30 % fuel, amounts from 0.01 to 500, some dates on 29 February and on the 12-month limits, fixed seed. Record it in the Test Data table." |
