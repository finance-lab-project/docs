# Finance Lab documentation contributors

Read the [shared Finance Lab instructions](.github/copilot-instructions.md) together with this file. The shared profiles and skills in this checkout are pinned in [the governance revision](.github/finance-lab-agents.rev).

This repository owns the Docusaurus handbook, user guides and architecture decision records. Link to the authoritative implementation, design token source or release record for a claim. Use synthetic data in worked examples and keep source attribution when importing a decision or diagram.

Use the [product backlog](https://github.com/finance-lab-project/product#product-backlog) for public work. Anton selects the issue. Open one draft PR in each affected repository against `main` with `Refs finance-lab-project/product#N`. Keep one handoff in that issue, including review, checks and merged revisions. Keep it open until all components and required product pins are accepted. Anton marks drafts ready and merges after passing CI and independent Codex or Copilot review on the current head.

Use the committed lockfile and Node.js 24.22.3. Run `npm ci` and `npm run build` from the repository root. Check internal links and assets under the configured `/docs/` prefix. The hosted job is `Documentation / verify`.
