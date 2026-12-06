# Design and component index

The Finance Lab interface uses Material Design 3 and compact analytical layouts. Each financial amount needs a visible label, currency and period. Make the save state and keyboard focus visible. Keep a recorded zero distinct from missing data. Readers can change languages in one action. Workspace layout preferences belong in Settings.

| Budget artifact | Status | Evidence |
| --- | --- | --- |
| Monthly category card | Accepted proposal. The amount available including carryover has the strongest emphasis. Desktop reads across the card and mobile stacks the same fields. | [Decision, fixture and original captures](https://github.com/finance-lab-project/finance-lab/issues/208) |
| Monthly income view | Merged into the product integration build with English and Russian views. | [Frontend change](https://github.com/finance-lab-project/frontend/pull/27) and [root browser test](https://github.com/finance-lab-project/product/pull/1) |
| Reusable foundations and component gallery | Browse the synthetic March grocery example or compare Storybook states in English and Russian. The index identifies the previewed source revision. | [Public design index](https://finance-lab-project.github.io/frontend/), [Budget example](https://finance-lab-project.github.io/frontend/preview/foundations.html), [component stories](https://finance-lab-project.github.io/frontend/storybook/) |

The [frontend repository](https://github.com/finance-lab-project/frontend) owns React components, translations and design tokens. The [handbook](https://github.com/finance-lab-project/docs) records navigation and rationale. An accepted proposal can precede implementation and release. Include the source revision, screenshots on both viewports, locale and release evidence when promoting an entry.
