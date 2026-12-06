# Finance Lab documentation

Use Node.js 24.22.3 and the committed npm lockfile. Run `npm ci` followed by `npm run build` for the static site in `build/`. Run `npm start` for a local preview. The configured project URL prefix is `/docs/`.

The [handbook](docs/index.md) owns the product guides and architecture decisions imported from [backend](https://github.com/finance-lab-project/backend/tree/3fb9dba88c46d3afe3db796ce7b3357c168dcdab). For documentation evidence tests, use JDK 25 and run `mvn test` beside a checkout of that backend revision at `../backend`, or pass `-Dbackend.checkout=/path/to/backend`.
