# Engineering handbook

## Repository ownership

The [reviewed architecture decision](https://github.com/finance-lab-project/docs/blob/main/docs/repository-boundaries.md) preserves the modular Spring application and SQLite during incremental React migration. The [root repository](https://github.com/finance-lab-project/product) pins four public repositories as Git submodules. The backend authenticates the owner, calculates amounts and persists changes. React formats the typed results in the selected locale.

```mermaid
flowchart TD
  Root["Product revision"] --> UI["React bundle"]
  Root --> Java["Spring application"]
  Root --> Handbook["Handbook revision"]
  Root --> Status["Monitoring revision"]
  UI --> API["Owner-scoped Budget API"]
  API --> Java
  Java --> DB["SQLite"]
```

## How a change reaches main

The issue records the expected outcome, owner and exact inputs. A maintainer triages external suggestions; Anton explicitly selects work before an agent or contributor starts. An internal handoff identifies the approved repository and base commit, scope, acceptance examples and verification commands. For user-interface work, a designer records the accepted proposal and its editable revision. A backend-only issue can proceed directly to implementation.

```mermaid
flowchart TD
  T["Triaged issue"] --> D{"UI design needed?"}
  D -->|Yes| Design["Reviewed proposal"]
  D -->|No| Work["Implementation PR"]
  Design --> Work
  Work --> Checks["Independent review and CI"]
  Checks -->|Changes requested| Work
  Checks -->|Accepted head| Merge["Protected merge"]
  Merge --> Receipt["Issue and verification links"]
```

The reviewer checks the exact PR head, findings and acceptance evidence. A new push requires checks and review on that revision. Preserve the issue and branch when correcting a finding. The historical [sprint tracker](https://github.com/finance-lab-project/finance-lab/issues/243) and [context builder issue](https://github.com/finance-lab-project/finance-lab/issues/236) retain earlier evidence; use the current [product governance queue](https://github.com/finance-lab-project/product/issues/83) and [Context Builder](https://github.com/finance-lab-project/product/issues/86) instead of obsolete automatic pickup or merge directions. Consult the destination repository’s contributor instructions and any pinned shared catalog before starting. The [public observability portal](https://finance-lab-project.github.io/observability/) reports measured activity. Provider token counts can be unavailable.

## Classify product work by discipline

The canonical queue is [product issues](https://github.com/finance-lab-project/product/issues). Use three independent dimensions:

- Milestone: the owner-approved release outcome and scope. Do not add a milestone merely for a learning topic.
- `component:*` and `type:*`: owning implementation area and work type. Preserve these and existing metadata.
- `discipline:*`: the professional competency materially exercised by the outcome or acceptance evidence. Apply one or a few relevant labels; more than one is appropriate where the issue truly spans disciplines. Labels are descriptive, not priorities, assignees, dependencies, permissions, workflow triggers or release gates. Do not change issue scope merely to fit a label.

| Label suffix (prefix each with `discipline:`) | Use when the work materially exercises |
| --- | --- |
| software-engineering | Java, Spring, SQL, React, Go or other implementation, testing, debugging and code quality |
| system-design | Request/data flows, capacity, concurrency, scaling, consistency, resilience or distributed-system tradeoffs |
| architecture | Component and service boundaries, architectural alternatives, ADRs, evolution and architecture fitness |
| business-analysis | User outcomes, domain terminology, financial business rules, use cases, stakeholder needs and acceptance scenarios |
| system-analysis | Functional and non-functional requirements, process/sequence/state models, data models, interfaces and traceability |
| product-management | Value, roadmap, prioritization, scope, feedback, cost and outcome evaluation |
| technical-leadership | Technical planning, coordination, review, risk, retrospectives and engineering improvement |
| devops-sre | CI/CD, infrastructure, deployment, reliability, observability and recovery |
| security | Authentication, authorization, privacy, threat modeling, secrets and security verification |
| data-engineering | Storage, schemas, SQL, data integrity, pipelines, analytics and temporal data |

For example, [the category save](https://github.com/finance-lab-project/product/issues/91) has software engineering, system design and system analysis labels; [its interaction design](https://github.com/finance-lab-project/product/issues/64) covers business and system analysis. Classify open issues during intake and revisit labels when scope changes; keep existing release scope and ownership unchanged. The December 13, 2026 initial backfill covered 218 open issues; future counts are live, not fixed targets. A label is not evidence that a person has mastered the skill.

### Discipline views

Keep the existing private GitHub Project, status values, backlog and release views. Use five additional saved table views with the following filters. These are configuration recipes; a maintainer with Project edit access must create/save the views if they do not already exist. A label added to an issue does not itself add that issue to the Project. Check that the canonical issues are present before comparing view counts. Preserve the existing Project intake policy and do not duplicate items.

| View | GitHub Projects filter |
| --- | --- |
| Engineering | `repo:finance-lab-project/product is:issue is:open label:"discipline:software-engineering","discipline:data-engineering","discipline:devops-sre","discipline:security"` |
| Architecture | `repo:finance-lab-project/product is:issue is:open label:"discipline:architecture"` |
| System Design | `repo:finance-lab-project/product is:issue is:open label:"discipline:system-design"` |
| Analysis | `repo:finance-lab-project/product is:issue is:open label:"discipline:business-analysis","discipline:system-analysis"` |
| Management | `repo:finance-lab-project/product is:issue is:open label:"discipline:product-management","discipline:technical-leadership"` |

Use comma-separated values of the same field for OR according to [GitHub Projects filtering](https://docs.github.com/en/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/filtering-projects). Show title, status, milestone and labels; retain existing owner/priority fields if available. Group by milestone or status as useful. Do not change statuses, custom fields, automation or membership merely to create a view. These views are independent of release eligibility.

## Proportionate software development lifecycle

For substantial functionality, use the following evidence chain within existing canonical issues and linked PRs. Combine stages in one issue where practical; a small bug fix may need only a reproduction, focused design note, test and review. For significant decisions, Anton drafts the first meaningful analysis/design or critical code example, then uses AI for alternatives, feedback, routine implementation and review.

| Stage | Expected evidence |
| --- | --- |
| Product management | Problem, user outcome, scope/non-goals, priority and owner decision |
| Business analysis | Use case, relevant business rules/decision table, domain terminology and synthetic acceptance examples; BPMN or an activity diagram if the workflow warrants it |
| System analysis | Functional/non-functional requirements, data/API contracts, normal and exception flows, traceability to tests; ERD, UML sequence/state/activity diagrams as appropriate |
| System design and architecture | Data/control flow, key constraints, alternatives, assumptions about load/failure, and ADR for a consequential decision. Prefer the simplest justified design; measurements and assumptions are distinct. |
| Software engineering | Focused component change linked to the canonical issue; runnable tests, synthetic data and exact revision |
| Quality and review | Acceptance evidence, CI checks, independent Codex or Copilot review of current head, resolved findings; revalidate after a push |
| Operations and release | Reviewed component pins, integration evidence, artifact and rollback baseline; existing backup/independent restore, owner dispatch, live verification and publication safeguards |
| Technical leadership | Brief reflection on results, tradeoffs, risks and improvements after the release or hold decision |

Use requirements and designs that are proportional to the real product change, not separate paperwork for each stage. The first example is [v0.7.0 Budget and Application Shell](https://github.com/finance-lab-project/product/milestone/10): the #64 and #65 financial examples feed #91 and #92; the original acceptance criteria, SQLite scope, dependencies and component ownership remain authoritative. Link decision notes/diagrams to exact source revisions, tests and accepted issue evidence. Public examples must be synthetic and sanitized. No new release gate or automatic agent assignment is introduced by this guidance.

### Management cadence

- After a release or explicit hold/defer decision, use a short retrospective: compare planned and delivered outcomes, evidence, technical risks and AI assistance, then select at most 1–3 improvements. The first is [v0.7.0 retrospective](https://github.com/finance-lab-project/product/issues/225). Keep a post-release retrospective outside the milestone so it cannot block the release it evaluates.
- Once per calendar month, review actual product outcomes, active/blocked work, scope, cost, risk, dependencies and capacity. Maintain decisions in the evergreen [monthly roadmap review](https://github.com/finance-lab-project/product/issues/226); use dated comments rather than duplicate issues. Anton chooses the next priorities and explicitly accepts any proposed scope changes. This is a manual review cadence, not a workflow schedule.

Follow the current [product instructions](https://github.com/finance-lab-project/product/blob/main/AGENTS.md), [release policy](https://github.com/finance-lab-project/product#product-releases), and [release planning record](https://github.com/finance-lab-project/product/issues/84). Anton alone selects work, merges and authorizes production; passing checks and independent review remain required. Preserve the existing hold, rollback, backup and publication controls. Neither an issue label, a completed milestone, a monthly review nor a retrospective can grant deployment authority.

## Reading the first public observability trace

Open the [public observability portal](https://finance-lab-project.github.io/observability/) without signing in; it loads the reference trace for [observability PR #5](https://github.com/finance-lab-project/observability/pull/5) (*Move monitoring and public status into observability*) by default on both desktop and mobile. The PR opened at `2026-12-06T04:46:44Z` and merged at `2026-12-06T05:12:18Z` (`25m 34s` elapsed across 3 commits, 3 review jobs and 3 CI jobs).

To follow one observed CI job interval from the portal to its source run:

1. In **Execution waterfall** (*Runner wall time*), select the first CI bar after commit `436686c` (`04:46:42Z`).
2. Follow the bar's link to [CI job run 47609863213](https://github.com/finance-lab-project/observability/actions/runs/47609863213/job/145956823187), which ran from `2026-12-06T04:46:50Z` to `2026-12-06T04:47:11Z` (`21s` runner wall time, `success`).

**Measured vs. unavailable spans:**

- **Measured timestamps:** GitHub PR `opened`, `closed` and `merged` timestamps, commit timestamps, review submission timestamps, and GitHub Actions runner job `start` and `end` wall-time intervals (UTC), which **Export OTLP JSON** reconstructs as OpenTelemetry spans.
- **Unavailable provider spans:** Model calls, inference duration, model identifiers and per-stage token counts require provider instrumentation and are unavailable in the public trace. Production deployment is also unmarked (`No linked receipt`).

## Engineering journal

| Date, Moscow | Verified event | Evidence |
| --- | --- | --- |
| December 4, 2026 | The repository decision passed independent review. | [Architecture receipt](https://github.com/finance-lab-project/finance-lab/issues/234) |
| December 5, 2026 | Backend published v0.5.0 with its checksum. Production acceptance is tracked separately. | [Backend release](https://github.com/finance-lab-project/backend/releases/tag/v0.5.0) |
| December 6, 2026 | A recursive root checkout built the Spring JAR with React and passed the synthetic two-owner Budget journey. | [Product integration run](https://github.com/finance-lab-project/product/actions/runs/47617295537) |
| December 6, 2026 | GitHub Pages deployed the public observability portal. | [Deployment](https://github.com/finance-lab-project/observability/actions/runs/47631645785) |

For current release history, use the [product releases](https://github.com/finance-lab-project/product/releases), [historical backend releases](https://github.com/finance-lab-project/backend/releases) and [production acceptance issue](https://github.com/finance-lab-project/backend/issues/2).
