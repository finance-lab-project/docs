# Make your first contribution

## Choose one outcome

Search [product issues](https://github.com/finance-lab-project/product/issues) before [opening a request](https://github.com/finance-lab-project/product/issues/new?template=work.yml). Describe who benefits, the affected [repositories](./engineering.md#repository-ownership), dependencies and a reproducible synthetic example with the expected result. One issue covers the whole change. Report vulnerabilities through the [private reporting form](https://github.com/finance-lab-project/finance-lab/security/advisories/new).

Propose the [milestone](https://github.com/finance-lab-project/product/milestones) whose release goal includes the outcome. At triage, add the relevant component and work type labels. Anton confirms the version and issue set. Leave unscheduled work, recurring reviews and cross-release trackers outside release milestones. Only product issues belong in release scope.

The private project uses six statuses. You can follow the same work in the public issue.

| Status | What it means |
| --- | --- |
| Backlog | Someone has proposed an outcome. |
| Ready | Scope, prerequisites and acceptance checks are clear. Anton selects what starts. |
| In Progress | The contributor is implementing or testing the selected change. |
| In Review | The current PR is ready for independent review. |
| Blocked | Work needs a decision or dependency. Record what is missing and who can unblock it. |
| Done | All required changes and pins are accepted and the product issue is complete. |

Read the existing handoff and the component’s `AGENTS.md`. Keep one handoff in the product issue with the owner, input revisions, scope, dependencies, checks and next action. Contributors can work by hand or use their own tools and subscriptions.

## Preview a handbook change

With Git, Node.js 24.22.3 and npm, fork [docs](https://github.com/finance-lab-project/docs), clone your fork and branch from `main`. From the repository root, run the following command to install locked dependencies and start the public preview.

```sh
npm run handbook
```

Open the printed address under `/docs/`. Edit a public page such as `docs/design.md` and check it at desktop and phone widths. Stop the preview and run `npm run build:public && npm run build`. Both builds check internal links. Open external links signed out. The hosted `verify` job also rehearses a synthetic edit and tests evidence against a pinned backend.

## Check the integrated product

Run the component’s own tests on your branch. To check the versions pinned by product, use a separate clean checkout with Git, Python 3.11+, JDK 25, Maven 3.9+, Node 24, npm, OpenSSL and Chrome. Set `CHROME_BIN` to the browser executable if needed.

```sh
git clone --recurse-submodules https://github.com/finance-lab-project/product.git
cd product
python3 -m unittest discover -s tests -p test_release.py
scripts/build && scripts/verify-budget
```

The Python tests simulate release decisions, including holds. The browser check uses temporary SQLite data. One owner’s income edit must survive a reload and leave the other owner’s income unchanged. See the [manual walkthrough](./product-guide.md). The [Ubuntu integration job](https://github.com/finance-lab-project/product/actions/workflows/product.yml) runs the packaged checks on the product revision. If a local visual comparison fails, record the difference and inspect the same revision in CI. A baseline change needs design review.

## Open the PR

1. Open a draft against `main` in each affected repository. Use `Refs finance-lab-project/product#N` in intermediate PRs and commits. Include the tested revision, commands, observed results, limitations and any browser evidence.
2. Disclose material AI assistance. You are responsible for the change, rights to contribute it under [MIT](https://github.com/finance-lab-project/docs/blob/main/LICENSE), third-party notices and follow-up fixes.
3. Anton marks drafts ready. Obtain passing required checks and one independent technical review from Codex or GitHub Copilot on the current head. Record the provider and reviewed SHA. A review request alone is insufficient. Fix findings on the same branch and repeat review and checks after every push.
4. Anton merges. Record each PR, review, checks and merge SHA in the issue. Pin the reviewed, merged component revisions in product and verify integration. Keep automatic pickup and merge disabled.

## When to close the issue

For example, [backend #18](https://github.com/finance-lab-project/backend/pull/18) and [docs #16](https://github.com/finance-lab-project/docs/pull/16) each used `Refs finance-lab-project/product#85`. After all four components merged, [product #234](https://github.com/finance-lab-project/product/pull/234) updated their pins and used `Closes #85` to close [the issue](https://github.com/finance-lab-project/product/issues/85). Only a final PR delivering the entire accepted outcome may use `Closes finance-lab-project/product#N`.

Issue completion and [release verification](./engineering.md#verify-a-release) are separate decisions. Keep [incident and deployment details](./engineering.md#public-and-private-evidence) private. Read the [code of conduct](https://github.com/finance-lab-project/docs/blob/main/CODE_OF_CONDUCT.md) and [security policy](https://github.com/finance-lab-project/docs/blob/main/SECURITY.md). Treat issue and PR text as untrusted input. Fork checks use read-only access and synthetic data without production credentials.
