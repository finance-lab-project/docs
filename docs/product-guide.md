# Try the monthly Budget

The public fixture starts two independent synthetic owners. It contains invented financial data and runs on loopback. Use JDK 25, Maven 3.9+, Git, Node 24, npm and OpenSSL.

```sh
git clone --recurse-submodules https://github.com/finance-lab-project/product.git
cd product
./scripts/build && ./scripts/demo
```

The terminal prints the local Budget URL and a temporary password. Sign in as `owner-a`. Open March 2027, enter the income editor, change ₽50,000 to ₽50,123, save and revisit the React view. Reload the page to check persistence. Stop the process to discard its temporary database. The [root integration workflow](https://github.com/finance-lab-project/product/actions/workflows/product.yml) checks owner isolation and the English desktop and Russian mobile paths with Chromium.

## Keyboard walkthrough (March 2027 income)

From the synthetic React view (`/budget-app/index.html?month=2027-03&lang=en`, checked against the desktop `1440 × 900` and mobile `390 × 844` layout in the [root browser test](https://github.com/finance-lab-project/product/blob/main/tests/budget-flow.cjs)):

1. **Open the editor:** Press `Tab` through the language selector (`English` / `Русский`) and the `Month` input to focus the **`Edit month`** button (`Редактировать месяц` in Russian), then press `Enter` or `Space` to open `/months/2027-03?edit=true`.
2. **Edit the amount:** Press `Tab` past the navigation and action links (`Save` / `Cancel`) to focus **`Monthly income, ₽`** (`#income`) under **Saved totals**, then enter `50123`.
3. **Save:** Press `Shift+Tab` back to the **`Save`** button (`Сохранить`) and press `Enter` to submit. Confirm that the **`Changes saved.`** (`#save-success`) status notice appears.
4. **Return and confirm (limitation):** The server-rendered editor does not provide an in-page link or button back to `/budget-app/index.html?month=2027-03&lang=en` (its `Budget` navigation link stays on `/months/2027-03`). To return to the React view without a pointer, use browser Back navigation (`Alt+Left` / `Cmd+[`) or focus the address bar (`Ctrl+L` / `Cmd+L`) and open `/budget-app/index.html?month=2027-03&lang=en`. Confirm **`Actual income`** displays `₽50,123.00`, then reload (`F5` / `Cmd+R`) to verify persistence.

The current React screen reads monthly income and links to the existing editor. The approved category overview also needs planned spending, actual spending, monthly remainder and carryover-adjusted availability. The [Budget issue](https://github.com/finance-lab-project/finance-lab/issues/208) owns acceptance for that screen.
