import { defineConfig, passthroughImageService } from 'astro/config';
import starlight from '@astrojs/starlight';

const docsBase = process.env.DOCS_BASE ?? '/spit-roast';

export default defineConfig({
  site: 'https://averyfreeman.github.io',
  base: docsBase,
  image: {
    service: passthroughImageService(),
  },
  integrations: [
    starlight({
      title: 'Spit-Roast',
      description:
        'Polyglot documentation plugin for Hermes, Pi Coder, Codex, and Antigravity: dynamic language profiles, idiomatic docstrings, Starlight sites, terminal demos, and GitHub Pages.',
      logo: {
        src: './src/assets/logo.svg',
      },
      favicon: '/favicon.svg',
      head: [
        { tag: 'link', attrs: { rel: 'icon', type: 'image/png', href: `${docsBase}/favicon-96x96.png`, sizes: '96x96' } },
        { tag: 'link', attrs: { rel: 'shortcut icon', href: `${docsBase}/favicon.ico` } },
        { tag: 'link', attrs: { rel: 'apple-touch-icon', sizes: '180x180', href: `${docsBase}/apple-touch-icon.png` } },
        { tag: 'link', attrs: { rel: 'manifest', href: `${docsBase}/manifest.json` } },
        { tag: 'meta', attrs: { name: 'theme-color', content: '#0D9488' } },
      ],
      customCss: ['./src/styles/custom.css'],
      social: [
        {
          icon: 'github',
          label: 'GitHub',
          href: 'https://github.com/averyfreeman/spit-roast',
        },
      ],
      editLink: {
        baseUrl: 'https://github.com/averyfreeman/spit-roast/edit/main/site/',
      },
      sidebar: [
        {
          label: 'Guides',
          items: [
            { label: 'Getting Started', slug: 'guides/getting-started' },
            { label: 'Workflow Stages', slug: 'guides/workflow-stages' },
            { label: 'Dynamic Language Profiles', slug: 'guides/dynamic-profiles' },
            { label: 'Tier 2 Extension Packs', slug: 'guides/tier2-extension-packs' },
          ],
        },
        {
          label: 'Architecture',
          items: [
            { label: 'Core Component Blueprint', slug: 'architecture/blueprint' },
            { label: 'Architecture Decisions (ADRs)', slug: 'architecture/adrs' },
          ],
        },
        {
          label: 'Reference',
          items: [{ autogenerate: { directory: 'reference' } }],
        },
      ],
    }),
  ],
});
