# Repository boundaries for the React migration

December 4, 2026 · [Architecture issue #234](https://github.com/finance-lab-project/finance-lab/issues/234)

## Current ownership

The component repositories now receive changes directly. The backend owns Spring Boot, the database, authentication, calculations and the API. The frontend owns React, the Material 3 components, translations and the typed client. This handbook owns product and contributor guides. Observability owns metrics, dashboards, monitoring configuration and the public status generator. Private backup and recovery run in release-operations.

The [product root](https://github.com/finance-lab-project/product) pins all four public components and verifies a synthetic two-owner Budget journey. New root releases require live acceptance after recovery. The published [v0.5.0 binary and checksum](https://github.com/finance-lab-project/backend/releases/tag/v0.5.0) stay in backend.

[Product #80](https://github.com/finance-lab-project/product/issues/80) retains two design proposals closed without merging. [PR #232 at 50a8145](https://github.com/finance-lab-project/finance-lab/pull/232/files/50a8145623024d306496bb14029089e36c17cab0) contains the workspace navigation, static Budget proposal and bilingual template changes. [PR #205 at a896a76](https://github.com/finance-lab-project/finance-lab/pull/205/files/a896a769ffa33deced691d3aa3595c31b94e5748) includes the responsive application, editing and public status design. Their overlapping templates are proposals. Preserve the signed-in Thymeleaf route while qualifying each React screen. Review status-page changes in observability.

## Ownership and steady-state destinations

[Repository ownership](./engineering.md#repository-ownership) maps current contributions to their destinations. The [original rollout plan](https://github.com/finance-lab-project/docs/blob/ff2c97ad7c436fc2d8247ad01f1dca8fcf8d7675/docs/repository-boundaries.md#original-december-4-rollout-decision) records where work started before the split.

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

1. **Design and mock UI.** Use the [accepted design](./design.md) and synthetic fixtures. From the product root, run `cd frontend && npm ci`, followed by `npm run dev:mock` or `npm run storybook`.
2. **Backend.** Check the versioned read-only contract against the existing domain logic and owner-scoped reads. Authenticate through the existing same-origin session and retain CSRF protection for writes. Use separate synthetic owners in integration tests. For March groceries, 18,000 RUB planned and 16,500 RUB spent give a 1,500 RUB monthly remainder. Missing incoming carryover gives unknown availability. An explicit zero gives 1,500 RUB available. Verify backend, contract example and typed client agree.
3. **Integration.** Review the desktop and phone screens in both languages. Run the repository's required `verify` job, including Maven and browser acceptance. Keep the previous route available until the new read-only slice passes. The operator can restore the prior route or known-good release. This slice needs no database migration.
4. **Release.** Pin the reviewed component revisions in product and build that exact combination. If integration fails, retain the last verified combination. Follow the [release checks and hold procedure](./engineering.md#verify-a-release).

## Legacy repositories

The new product code starts from the active Finance Lab application. Archived prototypes are optional references. Their Java modules are absent from the active Maven dependencies. The [retention inventory](./archive-retention.md) records historical links and the earlier disposition. Ownership, names and visibility can be handled separately from the first product PR.

For archives leaving the organization, remove or replace public-facing links that will require personal-account access. Reusing a repository's old name removes GitHub's redirect, so point contributors to the new canonical repository explicitly. Audit the contents, history and licenses of any source selected for public reuse. Publish only the reviewed product sources and keep the archive inventory for private repositories out of public artifacts. [GitHub transfer behavior](https://docs.github.com/en/repositories/creating-and-managing-repositories/transferring-a-repository)
