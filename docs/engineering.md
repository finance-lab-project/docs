# Engineering handbook

## Repository ownership

Start in [product](https://github.com/finance-lab-project/product). It owns the public queue, milestones, integration checks, release manifests and new releases. Use its [private reporting form](https://github.com/finance-lab-project/product/security/advisories/new) for vulnerabilities in any component. Each product revision pins four components as Git submodules.

| Send a PR to | What belongs there |
| --- | --- |
| [backend](https://github.com/finance-lab-project/backend) | Spring application, identity, calculations, SQLite migrations and API contracts |
| [frontend](https://github.com/finance-lab-project/frontend) | React screens, typed client, components, design tokens and translations |
| [docs](https://github.com/finance-lab-project/docs) | This handbook, walkthroughs and architecture decisions |
| [observability](https://github.com/finance-lab-project/observability) | Metrics, dashboards, monitoring configuration and the public status renderer |

[.github](https://github.com/finance-lab-project/.github) maintains the organization profile and shared agent instructions. The operator handles deployment, backup, restore and rollback in private `release-operations`. The [legacy repository](https://github.com/finance-lab-project/finance-lab) preserves earlier releases and issue redirects. [Backend #5](https://github.com/finance-lab-project/backend/issues/5) tracks the cutover and the separate archive decision.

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

Follow the [contributor guide](./contribute.md) from intake through the component PRs. The [repository decision](https://github.com/finance-lab-project/docs/blob/main/docs/repository-boundaries.md) records the migration history.

## How a change reaches main

The issue records the expected outcome, owner and exact inputs. A maintainer triages external suggestions before a project agent takes work. An internal handoff identifies the approved repository and base commit, scope, acceptance examples and verification commands. For user-interface work, a designer records the accepted proposal and its editable revision. A backend-only issue can proceed directly to implementation.

Anton checks the independent review and required CI on the latest head before merging. Record the evidence in the product issue. The [Context Builder](https://github.com/finance-lab-project/product/issues/86) can assemble the pinned inputs for a handoff.

### Historical handoffs

The tracker links in this example preserve earlier evidence. Automatic pickup and agent merges are retired.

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

The reviewer checks the exact PR head, findings and acceptance evidence. A new push requires checks and review on that revision. Preserve the issue and branch when correcting a finding. The [sprint tracker](https://github.com/finance-lab-project/finance-lab/issues/243) documents agent pairing and handoff receipts. The [context builder issue](https://github.com/finance-lab-project/finance-lab/issues/236) tracks automation. Consult the destination repository’s contributor instructions and any pinned shared catalog before starting. The [public observability portal](https://finance-lab-project.github.io/observability/) reports measured activity. Provider token counts can be unavailable.

## Classify product work by discipline

Use the [product queue](https://github.com/finance-lab-project/product/issues) to answer three questions about an issue.

- **Where does it fit?** The milestone groups the work for a planned outcome. Anton approves release scope.
- **What changes?** Keep the existing `component:*` and `type:*` labels for the affected areas and kind of work.
- **Which skills does it exercise?** Add `discipline:*` labels for skills that the deliverable or its acceptance checks demonstrate. Revisit them when scope changes. They leave priority, ownership, permissions and release eligibility unchanged.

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

For example, [designing the expense editor](https://github.com/finance-lab-project/product/issues/64) calls for business and system analysis. [Saving a category](https://github.com/finance-lab-project/product/issues/91) adds software engineering and system design to system analysis. The labels help you find the work. Use the linked decisions, code and tests to assess what someone can explain independently.

### Discipline views

A maintainer with project edit access can save these five table views in the existing project. Check that the issues already belong to the project. Applying a label does not add an issue to a project. Keep the existing backlog, release plan, fields, six statuses and automation intact.

| View | GitHub Projects filter |
| --- | --- |
| Engineering | `repo:finance-lab-project/product is:issue is:open label:"discipline:software-engineering","discipline:data-engineering","discipline:devops-sre","discipline:security"` |
| Architecture | `repo:finance-lab-project/product is:issue is:open label:"discipline:architecture"` |
| System Design | `repo:finance-lab-project/product is:issue is:open label:"discipline:system-design"` |
| Analysis | `repo:finance-lab-project/product is:issue is:open label:"discipline:business-analysis","discipline:system-analysis"` |
| Management | `repo:finance-lab-project/product is:issue is:open label:"discipline:product-management","discipline:technical-leadership"` |

[GitHub Projects filtering](https://docs.github.com/en/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/filtering-projects) treats comma-separated values of one field as alternatives. An issue can appear in several views. Show title, status, milestone and labels, then group by milestone or status as needed.

## Proportionate software development lifecycle

Keep the evidence in the existing issue and linked PRs. For a small fix, a reproduction, focused test and review may suffice. For a substantial feature, Anton drafts the first meaningful analysis, design or critical code example. AI can critique it, explore alternatives and help implement or review the change.

| Stage | Evidence to keep |
| --- | --- |
| Product management | User outcome, scope, exclusions, priority and owner decision |
| Business analysis | Use case, domain terms, rules or a decision table and synthetic acceptance examples |
| System analysis | Functional and non-functional requirements, contracts, normal and exception flows, and their tests |
| System design and architecture | Data flow, constraints, alternatives and failure modes. Separate measured load from assumptions. Record consequential choices in a decision note. |
| Software engineering | Focused component change, exact revision, runnable tests and synthetic fixtures |
| Quality and review | Acceptance results, passing CI and independent Codex or Copilot review of the latest commit. Resolve findings and repeat checks and review after a push. |
| Operations and release | Reviewed component pins, integration artifact, rollback baseline and the [release checks below](#verify-a-release) |
| Technical leadership | What to keep, change or stop after a release or hold decision |

For [v0.7.0](https://github.com/finance-lab-project/product/milestone/10), trace the editor’s decision table to the save and conflict tests in [#91](https://github.com/finance-lab-project/product/issues/91). Trace the [report glossary](https://github.com/finance-lab-project/product/issues/65) to the [annual totals](https://github.com/finance-lab-project/product/issues/92). A recorded zero counts toward the average. A missing observation does not. Link diagrams and examples to the relevant revisions and tests. The original issue criteria and SQLite scope still apply.

### Management cadence

- **Monthly roadmap review.** Add a dated comment to [#226](https://github.com/finance-lab-project/product/issues/226) once per calendar month. Compare outcomes, feedback, active and blocked work, cost, risk, dependencies and capacity. Propose priorities and one result to check next month. The [first review](https://github.com/finance-lab-project/product/issues/226#issuecomment-8151145218) records the two December releases. Anton selects work and approves any changes to scope or priority.
- **Retrospective.** After verified publication or an explicit decision to hold or defer, compare the plan with the evidence. Discuss one technical decision and what the owner can explain independently after working with AI. Record up to three improvements, each with an owner, acceptance criterion and proposed priority. Start with the [v0.7.0 retrospective](https://github.com/finance-lab-project/product/issues/225).

Both reviews sit outside the [release sequence](https://github.com/finance-lab-project/product/issues/84). They introduce no automated schedule, release gate or deployment authorization.

## Verify a release

1. Match the reviewed `releases/<tag>.json` on product `main` to the open milestone by version, number and exact issue set. Each issue must be completed. Agree deferrals with Anton, record the reason and destination, then update the scope and repeat the [read-only check](https://github.com/finance-lab-project/product/blob/main/.github/workflows/readiness.yml).
2. Verify the successful integration run on current `main`, component pins, immutable archive, JAR checksum and rollback baseline. The operator verifies a fresh backup and independent restore. Only Anton authorizes that exact candidate separately.
3. After live verification, the [release workflow](https://github.com/finance-lab-project/product#product-releases) rechecks scope and evidence before publishing. Check the tag target, downloaded files, release notes and signed-out status against the approved version. Anton closes the milestone through the verified workflow, which records and reads back the release URL.

**HOLD** if scope, revision or evidence changes, verification fails or authorization is missing. Keep the last verified release and record the blocker. Leave the milestone open on hold, rollback or failed publication. Revalidate before retrying. Neither a date nor a successful backup authorizes deployment.

### Reproduce a hold

From a clean product checkout with GitHub CLI read access, run `python3 scripts/scope.py v0.6.0`. This read-only check expects an open milestone. It rejects [milestone 9](https://github.com/finance-lab-project/product/milestone/9) after closure with `Expected the open milestone for this version`.

The [25 December review](https://github.com/finance-lab-project/product/issues/84) also found a scope mismatch. The [manifest at the time](https://github.com/finance-lab-project/product/blob/c1fa43fcfa985f77c0d614e1dd73597f5fb914da/releases/v0.6.0.json) listed only #81, while the milestone included #224. The owner kept the [verified baseline](https://github.com/finance-lab-project/backend/issues/2) until the scope was [reconciled](https://github.com/finance-lab-project/product/pull/239). The [decision record](https://github.com/finance-lab-project/backend/issues/3) confirms the 28 December release. Leave the closed milestone and published manifest unchanged.

## Public and private evidence

- **Public issue or PR.** Give a synthetic reproduction, expected and actual results, reviewed commits, public check links and a sanitized outcome. Link the published release when available.
- **Private incident record.** Keep the impact, timeline, affected systems, redacted diagnostics, mitigation, recovery checks and owner follow-up with the operator.
- **Private deployment record.** Keep host details, approval, exact artifact identity, backup and independent restore receipts, live checks, rollback decision and recovery evidence there.

Keep raw prompts, personal records, billing details and internal URLs out of public artifacts. Never paste passwords, keys or tokens into reports.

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
