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

## Engineering journal

| Date, Moscow | Verified event | Evidence |
| --- | --- | --- |
| December 4, 2026 | The repository decision passed independent review. | [Architecture receipt](https://github.com/finance-lab-project/finance-lab/issues/234) |
| December 5, 2026 | Backend published v0.5.0 with its checksum. Production acceptance is tracked separately. | [Backend release](https://github.com/finance-lab-project/backend/releases/tag/v0.5.0) |
| December 6, 2026 | A recursive root checkout built the Spring JAR with React and passed the synthetic two-owner Budget journey. | [Product integration run](https://github.com/finance-lab-project/product/actions/runs/47617295537) |
| December 6, 2026 | GitHub Pages deployed the public observability portal. | [Deployment](https://github.com/finance-lab-project/observability/actions/runs/47631645785) |

For current release history, use the [product releases](https://github.com/finance-lab-project/product/releases), [historical backend releases](https://github.com/finance-lab-project/backend/releases) and [production acceptance issue](https://github.com/finance-lab-project/backend/issues/2).

## Observability walkthrough

This walkthrough follows a public pull request through an observed CI interval, using the [public observability portal](https://finance-lab-project.github.io/observability/) and a [recent integration run](https://github.com/finance-lab-project/product/actions/runs/47617295537).

1. The portal shows the total duration of the observed CI job. This timestamp is measured from the run's start and completion events.
2. Provider spans for some steps may be unavailable in the portal if the CI environment does not expose them. In such cases, only the measured timestamps are displayed.
3. You can follow the linked source run to see the exact commit and the logs of the job, verifying the same start and end times reported by the portal.
