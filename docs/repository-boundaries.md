# Repository boundaries for the React migration

December 4, 2026 · [Architecture issue #234](https://github.com/finance-lab-project/finance-lab/issues/234)

## Current ownership

The component repositories now receive changes directly. The backend owns Spring Boot, the database, authentication, calculations and the API. The frontend owns React, the Material 3 components, translations and the typed client. This handbook owns product and contributor guides. Observability owns metrics, dashboards, monitoring configuration and the public status generator. Private backup and recovery run in release-operations.

The [product root](https://github.com/finance-lab-project/product) pins all four public components and verifies a synthetic two-owner Budget journey. New root releases require live acceptance after recovery. The published [v0.5.0 binary and checksum](https://github.com/finance-lab-project/backend/releases/tag/v0.5.0) stay in backend.

Two open design proposals inform the Budget migration. [PR #232 at 50a8145](https://github.com/finance-lab-project/finance-lab/pull/232/files/50a8145623024d306496bb14029089e36c17cab0) contains the workspace navigation, static Budget proposal and bilingual template changes. [PR #205 at a896a76](https://github.com/finance-lab-project/finance-lab/pull/205/files/a896a769ffa33deced691d3aa3595c31b94e5748) includes the responsive application, editing and public status design. Their overlapping templates are proposals. Preserve the signed-in Thymeleaf route while qualifying each React screen. Review status-page changes in observability.

## Original December 4 rollout decision

Open the first design-system, gallery and Budget API PRs against `finance-lab-project/finance-lab:main`. Put new React/TypeScript/Vite and Storybook sources under a top-level `frontend/` directory. Keep Java in the existing Maven tree. The first frontend PR creates its package manifest and lockfile there. This gives the sprint dispatcher one writable target and the release operator the existing repository, tag and workflow names. A directory on a feature branch has no effect on the deployed application until explicitly integrated.

## Ownership and steady-state destinations

| Area | First writable location in finance-lab | Target in finance-lab-project | Accountable for |
| --- | --- | --- | --- |
| Backend | `src/main/java`, `src/test`, `pom.xml`; introduce `contracts/openapi/` with the API PR | `backend` | Modular Java/Spring monolith, money calculations, transactions, identity and SQLite schema. Publishes the API contract and synthetic examples. |
| Frontend | `frontend/` | `frontend` | React screens, typed API client, Material 3 tokens, reusable components, RU/EN and stories. |
| Documentation | `docs/` | `docs` | Docusaurus handbook, user journeys, ADRs and links to versioned previews. |
| Observability | `ops/` | `observability` | Sanitized workflow and delivery measurements. Production operations remain with the release operator. |
| Organization | Existing `.github` repository | `.github` | Organization profile and shared contributor guidance. Repository-specific workflows stay with the code they verify. |

Use one [product issue](https://github.com/finance-lab-project/product/issues) for the outcome and one draft PR per affected repository. For a contract change, pin the provider and consumer revisions in the same handoff. Follow the [component PR instructions](./contribute.md#open-the-pr).

```mermaid
flowchart TD
    R["Budget screen in React"] --> H["Versioned Budget API"]
    T["Existing Thymeleaf routes"] --> B["Budget application service"]
    H --> B
    H --> I["Authenticated owner"]
    B --> S["Owner-scoped SQLite storage"]
```

## Contract, tests and rollback

Budget owns monthly inputs, carryover and available amounts. Investments owns accounts, trades, income and valuations. FIRE consumes their published summaries when calculating goal progress. Identity establishes the owner for each request. Preferences owns language and workspace settings. Keep module boundaries inside one JVM and one transactional database. Introduce dependency checks where a new boundary first lands. React renders the API's results and formats currency for the selected locale.

1. **Design and mock UI.** Under [#235](https://github.com/finance-lab-project/finance-lab/issues/235) and [#241](https://github.com/finance-lab-project/finance-lab/issues/241), implement the new design with synthetic fixtures. With the frontend lockfile present, the frontend bootstrap is `cd frontend && npm ci`, followed by `npm run dev:mock` or `npm run storybook`. These commands are acceptance criteria for #241.
2. **Backend.** Under [#246](https://github.com/finance-lab-project/finance-lab/issues/246), implement the versioned read-only contract using the existing domain logic and owner-scoped reads. Authenticate through the existing same-origin session and retain CSRF protection for writes. Use separate synthetic owners in integration tests. For March groceries, 18,000 RUB planned and 16,500 RUB spent give a 1,500 RUB monthly remainder. Missing incoming carryover gives unknown availability. An explicit zero gives 1,500 RUB available. Verify backend, contract example and typed client agree.
3. **Integration.** Under [#208](https://github.com/finance-lab-project/finance-lab/issues/208) and [#242](https://github.com/finance-lab-project/finance-lab/issues/242), review the desktop and phone screen in both languages. Run the repository's required `verify` job, including Maven and browser acceptance. Keep the previous route available until the new read-only slice passes. The operator can restore the prior route or known-good release. This slice needs no database migration.
4. **Extraction.** After the December 5 release window, move one source area at a time. Before making a destination canonical, seed it from reviewed active sources, establish its protected branch and CI, verify executor access and target selection with one hosted PR, then update source links. Keep a release manifest pinning backend SHA, frontend SHA, API version or digest, and compatible docs/observability revisions. Build and test those exact refs. If pairing fails, retain the last verified pair. Apply this sequence to [docs #238](https://github.com/finance-lab-project/finance-lab/issues/238) and [observability #239](https://github.com/finance-lab-project/finance-lab/issues/239) as they become ready.
5. **Release.** The December 12 release owner selects the verified subset under [#248](https://github.com/finance-lab-project/finance-lab/issues/248). Renaming the active repository would also change the dispatcher's exact repository match and affect release references. Migrate and verify those consumers before changing its name or retiring it.

## Legacy repositories

The new product code starts from the active Finance Lab application. Archived prototypes are optional references. Their Java modules are absent from the active Maven dependencies. The [retention inventory](./archive-retention.md) records historical links and the earlier disposition. Ownership, names and visibility can be handled separately from the first product PR.

For archives leaving the organization, remove or replace public-facing links that will require personal-account access. Reusing a repository's old name removes GitHub's redirect, so point contributors to the new canonical repository explicitly. Audit the contents, history and licenses of any source selected for public reuse. Publish only the reviewed product sources and keep the archive inventory for private repositories out of public artifacts. [GitHub transfer behavior](https://docs.github.com/en/repositories/creating-and-managing-repositories/transferring-a-repository)
