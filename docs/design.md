# Design and component index

The Finance Lab interface uses Material Design 3 and compact analytical layouts. Each financial amount needs a visible label, currency and period. Make the save state and keyboard focus visible. Keep a recorded zero distinct from missing data. Readers can change languages in one action. Workspace layout preferences belong in Settings.

| Budget artifact | Status | Evidence |
| --- | --- | --- |
| Monthly category card | Accepted proposal. The amount available including carryover has the strongest emphasis. Desktop reads across the card and mobile stacks the same fields. | [Decision, fixture and original captures](https://github.com/finance-lab-project/finance-lab/issues/208) |
| Monthly income view | Merged into the product integration build with English and Russian views. | [Frontend change](https://github.com/finance-lab-project/frontend/pull/27) and [root browser test](https://github.com/finance-lab-project/product/pull/1) |
| Reusable foundations and component gallery | Browse the synthetic March grocery example or compare Storybook states in English and Russian. The index identifies the previewed source revision. | [Public design index](https://finance-lab-project.github.io/frontend/), [Budget example](https://finance-lab-project.github.io/frontend/preview/foundations.html), [component stories](https://finance-lab-project.github.io/frontend/storybook/) |

The [frontend repository](https://github.com/finance-lab-project/frontend) owns React components, translations and design tokens. The [handbook](https://github.com/finance-lab-project/docs) records navigation and rationale. An accepted proposal can precede implementation and release. Include the source revision, screenshots on both viewports, locale and release evidence when promoting an entry.

## Brand and interaction rules

Use a calm, compact workspace with clear typography and short labels. A comparison table should keep related numbers aligned and units visible. Give one decision the strongest visual emphasis. For a monthly category, that decision is how much remains available after carryover. Use semantic surface, text, emphasis, status and focus tokens. Keep icon controls labeled and provide a text cue for errors and negative balances. Apply motion only when it explains a state change and respect reduced-motion preferences. [Material Design 3](https://m3.material.io/) · [Google Design](https://design.google/)

**Money and missing data.** The backend calculates monetary amounts. The frontend formats the returned amount and currency in the selected locale. Preserve the sign, precision and distinction between zero, unknown and unavailable exchange rates. In the March example, ₽18,000 planned less ₽16,500 spent leaves ₽1,500 this month. A recorded opening balance of ₽0 makes ₽1,500 available. Without a prior record, display the monthly remainder and explain why availability is unknown. [Accepted Budget fixture](https://github.com/finance-lab-project/finance-lab/issues/208)

**Editing and feedback.** Keep the value visible during validation, put an actionable error beside the affected field, and communicate save success or failure in text. Provide a retry where the operation can be repeated safely. Show the period and owner context clearly enough for readers to check that they are editing the intended record. These practices apply the usability principles of visibility, error prevention and recovery. [Nielsen Norman Group usability heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/)

**Language and access.** The RU/EN selector switches in one action and identifies the active language to assistive technology. Use locale-aware number and date formatting. Check Russian and English labels, long category names and negative amounts at phone and desktop widths. Verify reading order, keyboard access, visible focus, contrast, touch targets, zoom and reflow. Keep required controls reachable at both densities. Automated checks support the manual review of changed screens against WCAG 2.2 AA. [W3C accessibility criteria](https://www.w3.org/TR/WCAG22/)

**Workspace settings.** Visibility, order, density and reset belong in Settings. Preview the effect before applying a change. Preserve essential financial fields, month and navigation. Label synthetic preferences and previews wherever persistence or account settings have yet to ship.

## Working with the design source

1. Inspect the [frontend token source](https://github.com/finance-lab-project/frontend/blob/main/design/tokens.json) and the [components](https://github.com/finance-lab-project/frontend/tree/main/src/design). Primitive tokens hold base values. Semantic tokens express intent and component tokens bind that intent to a particular control. Change the source once and regenerate the consumers.
2. Exercise the affected component stories for normal, missing, error and long-label states. Confirm keyboard behavior, both locales and representative phone and desktop widths.
3. Attach the exact source revision and test evidence. The product manifest identifies the version that reached a specific release. The handbook records the decision and the source links.
