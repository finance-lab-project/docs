const publicPages = ['public-home.md', 'product-guide.md', 'engineering.md', 'design.md', 'contribute.md', 'roadmap.md'];
const publishPublic = process.env.FINANCE_LAB_PUBLIC_DOCS === 'true';

/** @type {import('@docusaurus/types').Config} */
module.exports = {
  title: 'Finance Lab',
  url: 'https://finance-lab-project.github.io',
  baseUrl: '/docs/',
  trailingSlash: true,
  onBrokenLinks: 'throw',
  markdown: {
    format: 'detect',
    mermaid: true,
    hooks: {onBrokenMarkdownLinks: 'throw'},
  },
  themeConfig: {
    navbar: {title: 'Finance Lab', items: [
      {to: '/product-guide', label: 'Budget', position: 'left'},
      {to: '/engineering', label: 'Engineering', position: 'left'},
      {to: '/contribute', label: 'Contribute', position: 'left'},
    ]},
  },
  themes: ['@docusaurus/theme-mermaid'],
  presets: [['classic', {
    docs: {
      routeBasePath: '/',
      sidebarPath: false,
      ...(publishPublic ? {include: publicPages} : {exclude: ['public-home.md']}),
    },
    blog: false,
    pages: false,
  }]],
};
