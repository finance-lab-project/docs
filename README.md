# Finance Lab documentation

Search [product issues](https://github.com/finance-lab-project/product/issues) before [opening a request](https://github.com/finance-lab-project/product/issues/new?template=work.yml&labels=component%3Adocs). Describe one outcome and list all affected components. Use the [private reporting form](https://github.com/finance-lab-project/finance-lab/security/advisories/new) for sensitive reports. See [contributing](CONTRIBUTING.md) for the PR workflow.

Use Node.js 24.22.3 and the committed npm lockfile. Run `npm ci` followed by `npm run build` for the static site in `build/`. Run `npm start` for a local preview. The configured project URL prefix is `/docs/`.

The [handbook](docs/index.md) owns the product guides and architecture decisions imported from [backend](https://github.com/finance-lab-project/backend/tree/3fb9dba88c46d3afe3db796ce7b3357c168dcdab). For documentation evidence tests, use JDK 25 and run `mvn test` beside a checkout of that backend revision at `../backend`, or pass `-Dbackend.checkout=/path/to/backend`.

## Public handbook

The [public handbook](https://finance-lab-project.github.io/docs/) includes the reviewed product walkthrough, architecture, workflow, design index and contributor path. `npm run build:public` creates that allowlisted edition under `build-public/`. The full reference build retains the imported historical pages. Add public pages to the allowlist only after reviewing the page and its linked assets. See [contributing](CONTRIBUTING.md).

GitHub Pages uses the **GitHub Actions** source in repository Settings → Pages. Pull requests run read-only builds and a fresh-checkout synthetic contribution rehearsal. Only a push to protected `main` can upload and deploy the public build. The deployment is followed by a signed-out browser check. To roll back documentation, revert the responsible PR through the protected branch; the deployment workflow rebuilds from that reviewed revision. The Pages environment records each previous deployment and its source.
