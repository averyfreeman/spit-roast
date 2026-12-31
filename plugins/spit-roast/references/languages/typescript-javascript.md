---
id: typescript-javascript
display_name: TypeScript / JavaScript
languages: [typescript, javascript]
tier: 1
manifests: [tsconfig.json, jsconfig.json, package.json, deno.json, deno.jsonc, pnpm-workspace.yaml]
extensions: [.ts, .tsx, .mts, .cts, .js, .jsx, .mjs, .cjs]
shebangs: [node, tsx, deno, bun]
doc_formats: [TSDoc, JSDoc]
default_doc_format: TSDoc (TypeScript) / JSDoc (JavaScript)
doc_generators: [typedoc, starlight-typedoc, api-extractor, jsdoc]
---

# TypeScript / JavaScript Profile

## Discovery signals

- Primary manifests: `tsconfig.json`, `jsconfig.json`, `package.json`, `deno.json` / `deno.jsonc`, `pnpm-workspace.yaml`, `turbo.json`, `nx.json`, lockfiles (`pnpm-lock.yaml`, `package-lock.json`, `yarn.lock`, `bun.lock`, `deno.lock`).
- Source roots: `src/`, `lib/`, `packages/*/src/`, `app/`, and entrypoints declared via `package.json` `exports`, `main`, `module`, `bin`, or `types`.
- Existing doc markers: `/** ... */` blocks using TSDoc (`@param name -`, `@returns`, `@remarks`, `@example`, `@throws`, `@deprecated`) or JSDoc (`@param {Type} name`), `typedoc.json`, `tsdoc.json`, or `eslint-plugin-tsdoc`.
- **Docs-site disambiguation:** A `package.json` living strictly inside a documentation directory (such as `docs/`, `site/`, or `website/`) whose dependencies are static-site tooling (`astro`, `@astrojs/starlight`, `vitepress`, `docusaurus`, `nextra`) is **docs-site infrastructure**, not evidence that the repository's primary source language is TypeScript or JavaScript. Report it under documentation roots instead of proposing a TS/JS docstring pass over the docs site.

## Default exclusions

- `node_modules/`, `dist/`, `build/`, `out/`, `.next/`, `.nuxt/`, `.astro/`, `.svelte-kit/`, `.turbo/`, `coverage/`, `.cache/`, and `.git/`.
- Generated declaration or codegen outputs: emitted `*.d.ts` files outside handwritten `types/` roots, `*.min.js`, `*.bundle.js`, `__generated__/`, `generated/`, and OpenAPI/GraphQL/Prisma generated clients.
- Exclude `*.test.*`, `*.spec.*`, `__tests__/`, `fixtures/`, and build config files (`vite.config.*`, `eslint.config.*`) unless explicitly opted in.

## Public surface

- Exported declarations (`export function`, `export class`, `export interface`, `export type`, `export enum`, `export const`) reachable from package entrypoints (`package.json` `exports` / `main` / `bin`) and barrel `index.ts` / `index.js` re-exports.
- For React/UI libraries, exported components and their props interfaces.
- Treat unexported module helpers and `@internal`-tagged symbols as private unless the user explicitly includes internal APIs.

## Confirmation questions

- Which workspace packages or source roots are in scope?
- Confirm dialect: **TSDoc** (`/** ... */` without redundant `{Type}` annotations) for `.ts`/`.tsx`/`.mts`/`.cts` and **JSDoc** (`{Type}` annotations where helpful) for plain `.js`/`.jsx`/`.mjs`/`.cjs` — or preserve an existing repo dialect (for example, JSDoc in TypeScript)?
- Should barrel re-exports (`index.ts`), React prop fields, CLI scripts, or `@internal` symbols be included?

## Docstring idioms

- Use `/** ... */` block comments immediately above exported declarations, methods, and public interface/type properties.
- **TSDoc (TypeScript default):** Start with a crisp summary sentence; use `@param name - description`, `@returns description`, `@remarks`, `@throws`, `@example`, and `@deprecated` only when evidenced. Do not repeat TypeScript static types inside `{...}` braces unless local repo lint rules require JSDoc syntax.
- **JSDoc (JavaScript default):** Include `@param {Type} name` and `@returns {Type}` only when types are clear from implementation or tests.
- Preserve existing `@ts-expect-error`, `eslint-disable`, `biome-ignore`, and directive comments (`"use strict"`, `"use client"`).
- Never invent runtime error cases, nullability guarantees, or browser/Node compatibility claims unsupported by code or tests.

## Validation and docs bridge

- Repository checks when available (using the repository's existing package manager): `tsc --noEmit`, `eslint` (especially `eslint-plugin-tsdoc` if configured), `biome check`, `prettier --check`, and the repo's test script (`vitest`, `jest`, `node --test`, `bun test`, `deno test`).
- Docs bridge: integrate with `typedoc` (or `starlight-typedoc` for Astro/Starlight sites, `@microsoft/api-extractor` for `.api.md` / DocModel output, or `jsdoc` for JS repos) when present or approved, linking generated API reference into the docs navigation rather than hand-copying signatures.
