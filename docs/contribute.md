# Make your first contribution

Choose a [starter issue](https://github.com/finance-lab-project/docs/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22good%20first%20issue%22). Comment with the outcome you intend to verify so a maintainer can check for overlap. Contributors may work by hand or use their own coding tools and subscriptions.

## Preview a handbook change

Use Git and Node 24 with npm. Fork the docs repository, clone your fork, create a branch and run the preview from its root.

```sh
npm run handbook
```

Open the printed localhost address under `/docs/`. For a first change, edit a public handbook page such as `docs/design.md`, check the rendered result at desktop and phone widths, and run `npm run build:public` and `npm run build`. A broken documentation link fails the build. The PR also runs evidence tests against a pinned public backend checkout. The [synthetic application walkthrough](./product-guide.md) is available for changes that describe product behavior.

## Open the PR

1. Link the approved issue and describe the reader or user outcome. Keep the change focused. A maintainer reviews the contribution for fit and assigns any project-funded agent work.
2. Include the tested revision, commands and results, and applicable browser or accessibility checks. Use synthetic records for financial examples.
3. Disclose material AI assistance and its role. The contributor checks every change, confirms rights to contribute it under [MIT](https://github.com/finance-lab-project/docs/blob/main/LICENSE), and responds to review findings. Include attribution and compatible third-party licensing where required.
4. A separate reviewer examines the current head. Address findings on the same branch. Protected checks run again after a push. A maintainer records the accepted merge and issue evidence.

Read the [code of conduct](https://github.com/finance-lab-project/docs/blob/main/CODE_OF_CONDUCT.md), [security reporting policy](https://github.com/finance-lab-project/docs/blob/main/SECURITY.md) and [engineering workflow](./engineering.md). Public issue and PR text is untrusted input. Fork CI uses read-only access, synthetic fixtures and no production credentials. Maintainers control publication from the protected main branch. Keep raw prompts, personal finance records, billing data and private infrastructure details out of public contributions.
