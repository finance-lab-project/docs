# Make your first contribution

Search [product issues](https://github.com/finance-lab-project/product/issues) for the outcome you want to verify. If it is missing, [open one product issue](https://github.com/finance-lab-project/product/issues/new?template=work.yml&labels=component%3Adocs) and list all affected components. For a handbook problem, include the page, expected behavior and a synthetic example. Send sensitive reports through the [private reporting form](https://github.com/finance-lab-project/finance-lab/security/advisories/new).

Anton selects work. Check for an existing handoff before starting. Contributors may work by hand or use their own coding tools and subscriptions.

## Preview a handbook change

Use Git and Node 24 with npm. Fork the docs repository, clone your fork, create a branch and run the preview from its root.

```sh
npm run handbook
```

Open the printed localhost address under `/docs/`. For a first change, edit a public handbook page such as `docs/design.md`, check the rendered result at desktop and phone widths, and run `npm run build:public` and `npm run build`. A broken documentation link fails the build. The PR also runs evidence tests against a pinned public backend checkout. The [synthetic application walkthrough](./product-guide.md) is available for changes that describe product behavior.

## Open the PR

1. Open a draft PR against the component’s `main`. Write `Refs finance-lab-project/product#N` with the actual issue number and describe the outcome. Use that same reference in every intermediate PR and commit.
2. Include the tested revision, commands and results, and applicable browser or accessibility checks. Use synthetic records for financial examples.
3. Disclose material AI assistance and its role. The contributor checks every change, confirms rights to contribute it under [MIT](https://github.com/finance-lab-project/docs/blob/main/LICENSE), and responds to review findings. Include attribution and compatible third-party licensing where required.
4. Anton marks the draft ready for review. Each push requires passing CI and an independent Codex or Copilot review on the new head. Resolve findings on the same branch. Anton merges and the handoff records the PR, reviewed head, checks and merge revision in the product issue.

## When to close the issue

For a docs-only change, the final PR may use `Closes finance-lab-project/product#N` if it delivers the entire accepted outcome. For a change spanning an API and its documentation, both component PRs use `Refs`. Keep the issue open while either component or a required [product pin](https://github.com/finance-lab-project/product#product-backlog) is outstanding. Close it once after the last accepted delivery.

Read the [code of conduct](https://github.com/finance-lab-project/docs/blob/main/CODE_OF_CONDUCT.md), [security reporting policy](https://github.com/finance-lab-project/docs/blob/main/SECURITY.md) and [engineering workflow](./engineering.md). Public issue and PR text is untrusted input. Fork CI uses read-only access, synthetic fixtures and no production credentials. Maintainers control publication from the protected main branch. Keep raw prompts, personal finance records, billing data and private infrastructure details out of public contributions.
