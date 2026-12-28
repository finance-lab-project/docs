# Try the monthly Budget

The public fixture starts two independent synthetic owners. It contains invented financial data and runs on loopback. Use JDK 25, Maven 3.9+, Git, Node 24, npm, OpenSSL and Chrome. Set `CHROME_BIN` to the browser executable if needed.

```sh
git clone --recurse-submodules https://github.com/finance-lab-project/product.git
cd product
./scripts/build && ./scripts/demo
```

The build uses the pinned components and includes browser tests. If the visual checks fail locally, compare the [product integration run](https://github.com/finance-lab-project/product/actions/workflows/product.yml) for that revision.

The terminal prints the local Budget URL and a temporary password. Sign in as `owner-a`. Open March 2027, enter the income editor, change ₽50,000 to ₽50,123, save and revisit the React view. Reload the page to check persistence. Stop the process to discard its temporary database. The root integration workflow checks owner isolation and the English desktop and Russian mobile paths with Chromium.

## Keyboard walkthrough (March 2027 income)

From the synthetic React view (`/budget-app/index.html?month=2027-03&lang=en`, checked against the desktop `1440 × 900` and mobile `390 × 844` layout in the [root browser test](https://github.com/finance-lab-project/product/blob/main/tests/budget-flow.cjs)):

1. **Open the editor:** Press `Tab` through the language selector (`English` / `Русский`) and the `Month` input to focus the **`Edit month`** button (`Редактировать месяц` in Russian), then press `Enter` or `Space` to open `/months/2027-03?edit=true`.
2. **Edit the amount:** Press `Tab` past the navigation and action links (`Save` / `Cancel`) to focus **`Monthly income, ₽`** (`#income`) under **Saved totals**, then enter `50123`.
3. **Save:** From the income field, press `Shift+Tab` twice. The first press focuses **`Cancel`** and the second focuses **`Save`** (`Сохранить`). Press `Enter` to submit. Confirm that the **`Changes saved.`** (`#save-success`) status notice appears.
4. **Return and confirm (limitation):** The server-rendered editor does not provide an in-page link or button back to `/budget-app/index.html?month=2027-03&lang=en` (its `Budget` navigation link stays on `/months/2027-03`). To return to the React view without a pointer, use browser Back navigation (`Alt+Left` / `Cmd+[`) or focus the address bar (`Ctrl+L` / `Cmd+L`) and open `/budget-app/index.html?month=2027-03&lang=en`. Check that **`Actual income`** shows 50,123 rubles (for example, `RUB 50,123.00` in English). Reload the page (`F5` / `Cmd+R`) and confirm that the amount is still 50,123 rubles.

The current React screen reads monthly income and links to the existing editor. The approved category overview also needs planned spending, actual spending, monthly remainder and carryover-adjusted availability. The [Budget issue](https://github.com/finance-lab-project/finance-lab/issues/208) owns acceptance for that screen.

## Glossary example: monthly remainder and spendable balance

For **March 2027 · Groceries** with **₽18,000** planned and **₽16,500** spent, the accepted [groceries-2027-03.json fixture](https://github.com/finance-lab-project/finance-lab/blob/27c2cec8b35cb9fdef9e223e75791ab5cc57c45b/docs/design/financial-workspaces/budget-monthly-r1/groceries-2027-03.json) in [Budget issue #208](https://github.com/finance-lab-project/finance-lab/issues/208) distinguishes a recorded **₽0** carryover from a **missing** carryover:

- **EN:** **Monthly remainder** is planned minus spent (`₽18,000 − ₽16,500 = ₽1,500`). With an explicit **₽0** incoming carryover, **available to spend** equals `₽1,500 + ₽0 = ₽1,500`. When incoming carryover is **missing** (`null`), monthly remainder stays **₽1,500**, but available to spend becomes **Unknown** because the balance before March 1 is unrecorded rather than zero.
- **RU:** **Остаток месяца** равен разнице плана и расходов (`₽18 000 − ₽16 500 = ₽1 500`). При явно зафиксированном входящем остатке **₽0** сумма **доступно к трате** составляет `₽1 500 + ₽0 = ₽1 500`. Если входящий остаток **не записан** (`null`), остаток месяца по-прежнему равен **₽1 500**. Без данных на начало месяца доступную сумму рассчитать нельзя, поэтому в этом поле отображается **«Неизвестно»**.

| Incoming carryover / Входящий остаток | Monthly remainder / Остаток месяца | Available to spend / Доступно к трате |
| --- | --- | --- |
| Explicit `₽0` / Зафиксировано `₽0` | `₽1,500` | `₽1,500` |
| Missing (`null`) / Отсутствует (`null`) | `₽1,500` | `Unknown` / `Неизвестно` |
