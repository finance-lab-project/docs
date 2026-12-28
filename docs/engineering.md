# Engineering handbook

## Repository ownership

Start in [product](https://github.com/finance-lab-project/product). It owns the public queue, milestones, integration checks, release manifests and new releases. Each product revision pins four components as Git submodules.

| Send a PR to | What belongs there |
| --- | --- |
| [backend](https://github.com/finance-lab-project/backend) | Spring application, identity, calculations, SQLite migrations and API contracts |
| [frontend](https://github.com/finance-lab-project/frontend) | React screens, typed client, components, design tokens and translations |
| [docs](https://github.com/finance-lab-project/docs) | This handbook, walkthroughs and architecture decisions |
| [observability](https://github.com/finance-lab-project/observability) | Metrics, dashboards, monitoring configuration and the public status renderer |

[.github](https://github.com/finance-lab-project/.github) maintains the organization profile and shared agent instructions. The operator handles deployment, backup, restore and rollback in private `release-operations`. The [legacy repository](https://github.com/finance-lab-project/finance-lab) preserves earlier releases, redirects and private vulnerability reporting. [Backend #5](https://github.com/finance-lab-project/backend/issues/5) tracks the cutover and the separate archive decision.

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

## Verify a release

1. Match the reviewed `releases/<tag>.json` on product `main` to the open milestone by version, number and exact issue set. Each issue must be completed. Agree deferrals with Anton, record the reason and destination, then update the scope and repeat the [read-only check](https://github.com/finance-lab-project/product/blob/main/.github/workflows/readiness.yml).
2. Verify the successful integration run on current `main`, component pins, immutable archive, JAR checksum and rollback baseline. The operator verifies a fresh backup and independent restore. Only Anton authorizes that exact candidate separately.
3. After live verification, the [release workflow](https://github.com/finance-lab-project/product#product-releases) rechecks scope and evidence before publishing. Check the tag target, downloaded files, release notes and signed-out status against the approved version. Anton closes the milestone through the verified workflow, which records and reads back the release URL.

**HOLD** if scope, revision or evidence changes, verification fails or authorization is missing. Keep the last verified release and record the blocker. Leave the milestone open on hold, rollback or failed publication. Revalidate before retrying. Neither a date nor a successful backup authorizes deployment.

### Reproduce a hold

From a clean product checkout with GitHub CLI read access, run `python3 scripts/scope.py v0.6.0`. This only reads public metadata. In the [held example](https://github.com/finance-lab-project/product/issues/84), [milestone 9](https://github.com/finance-lab-project/product/milestone/9) was already closed. The command exited nonzero with `Expected the open milestone for this version`. The milestone also included #224 alongside #81, while the [manifest](https://github.com/finance-lab-project/product/blob/main/releases/v0.6.0.json) listed only #81.

Leave the milestone and manifest unchanged. Keep the [verified baseline](https://github.com/finance-lab-project/backend/issues/2) and the [owner’s HOLD](https://github.com/finance-lab-project/backend/issues/3) until Anton reconciles scope and makes a new decision.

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
