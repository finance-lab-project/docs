# Try the monthly Budget

The public fixture starts two independent synthetic owners. It contains invented financial data and runs on loopback. Use JDK 25, Maven 3.9+, Git, Node 24, npm and OpenSSL.

```sh
git clone --recurse-submodules https://github.com/finance-lab-project/product.git
cd product
./scripts/build && ./scripts/demo
```

The terminal prints the local Budget URL and a temporary password. Sign in as `owner-a`. Open March 2027, enter the income editor, change ₽50,000 to ₽50,123, save and revisit the React view. Reload the page to check persistence. Stop the process to discard its temporary database. The [root integration workflow](https://github.com/finance-lab-project/product/actions/workflows/product.yml) checks owner isolation and the English desktop and Russian mobile paths with Chromium.

The current React screen reads monthly income and links to the existing editor. The approved category overview also needs planned spending, actual spending, monthly remainder and carryover-adjusted availability. The [Budget issue](https://github.com/finance-lab-project/finance-lab/issues/208) owns acceptance for that screen.

## Glossary example: monthly remainder and spendable balance

For **March 2027 · Groceries** with **₽18,000** planned and **₽16,500** spent, the accepted [groceries-2027-03.json fixture](https://github.com/finance-lab-project/finance-lab/blob/27c2cec8b35cb9fdef9e223e75791ab5cc57c45b/docs/design/financial-workspaces/budget-monthly-r1/groceries-2027-03.json) in [Budget issue #208](https://github.com/finance-lab-project/finance-lab/issues/208) distinguishes a recorded **₽0** carryover from a **missing** carryover:

- **EN:** **Monthly remainder** is planned minus spent (`₽18,000 − ₽16,500 = ₽1,500`). With an explicit **₽0** incoming carryover, **available to spend** equals `₽1,500 + ₽0 = ₽1,500`. When incoming carryover is **missing** (`null`), monthly remainder stays **₽1,500**, but available to spend becomes **Unknown** because the balance before March 1 is unrecorded rather than zero.
- **RU:** **Остаток месяца** равен разнице плана и расходов (`₽18 000 − ₽16 500 = ₽1 500`). При явно зафиксированном входящем остатке **₽0** сумма **доступно к трате** составляет `₽1 500 + ₽0 = ₽1 500`. Если входящий остаток **не записан** (`null`), остаток месяца по-прежнему равен **₽1 500**. Без данных на начало месяца доступную сумму рассчитать нельзя, поэтому в этом поле отображается **«Неизвестно»**.

| Incoming carryover / Входящий остаток | Monthly remainder / Остаток месяца | Available to spend / Доступно к трате |
| --- | --- | --- |
| Explicit `₽0` / Зафиксировано `₽0` | `₽1,500` | `₽1,500` |
| Missing (`null`) / Отсутствует (`null`) | `₽1,500` | `Unknown` / `Неизвестно` |
