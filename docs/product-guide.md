# Try the monthly Budget

The public fixture starts two independent synthetic owners. It contains invented financial data and runs on loopback. Use JDK 25, Maven 3.9+, Git, Node 24, npm and OpenSSL.

```sh
git clone --recurse-submodules https://github.com/finance-lab-project/product.git
cd product
./scripts/build && ./scripts/demo
```

The terminal prints the local Budget URL and a temporary password. Sign in as `owner-a`. Open March 2027, enter the income editor, change ₽50,000 to ₽50,123, save and revisit the React view. Reload the page to check persistence. Stop the process to discard its temporary database. The [root integration workflow](https://github.com/finance-lab-project/product/actions/workflows/product.yml) checks owner isolation and the English desktop and Russian mobile paths with Chromium.

The current React screen reads monthly income and links to the existing editor. The approved category overview also needs planned spending, actual spending, monthly remainder and carryover-adjusted availability. The [Budget issue](https://github.com/finance-lab-project/finance-lab/issues/208) owns acceptance for that screen.
