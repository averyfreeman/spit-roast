import { defineConfig, passthroughImageService } from 'astro/config';
import starlight from '@astrojs/starlight';

export default defineConfig({
  site: 'https://averyfreeman.github.io',
  base: process.env.DOCS_BASE ?? '/spit-roast',
  image: {
    service: passthroughImageService(),
  },
  integrations: [
    starlight({
      title: 'Spit-Roast',
      description:
        'Polyglot documentation plugin for Hermes, Pi Coder, Codex, and Antigravity: dynamic language profiles, idiomatic docstrings, Starlight sites, terminal demos, and GitHub Pages.',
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
