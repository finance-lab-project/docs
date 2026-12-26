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

Use the [product backlog](https://github.com/finance-lab-project/product#product-backlog) and the [component PR instructions](./contribute.md#open-the-pr). The sprint and automation records below are historical. Anton selects work, marks drafts ready and merges reviewed changes.

## How a change reaches main

The issue records the expected outcome, owner and exact inputs. A maintainer triages external suggestions before a project agent takes work. An internal handoff identifies the approved repository and base commit, scope, acceptance examples and verification commands. For user-interface work, a designer records the accepted proposal and its editable revision. A backend-only issue can proceed directly to implementation.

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
