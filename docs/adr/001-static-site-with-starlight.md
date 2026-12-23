# ADR 001: A Static Site with Astro Starlight

Status: accepted, 23 December 2026

## Context

wikilab is text that people read on phones and desktops. It has no accounts and
no backend. React was suggested as the easiest choice, not required. The shared
template, RustInit, is for applications with a Rust API and a React web app.

## Decision

Use [Astro](https://astro.build) with [Starlight](https://starlight.astro.build)
and publish the result on GitHub Pages.

- Pages are Markdown, so a contributor can edit one on GitHub without setting
  anything up.
- Navigation, search, dark mode, phone layout and accessible markup come with
  Starlight. In React we would build and maintain them.
- The search index is built with the site and runs in the browser. No service is
  needed.
- Facts about a tool are typed fields in the page's front matter. The build fails
  when one is missing or malformed.
- A React component can still be added to a single page, for example for the
  calculator that may come later.

## What We Take from the Template

| Convention | Here |
| --- | --- |
| README header, `docs/brand`, `CLAUDE.md`, `AGENTS.md`, ADRs, `docs/product` | Yes |
| pnpm, Node 22, seven-day wait for new versions, Dependabot, pinned actions, workflow audit | Yes |
| markdownlint, `.editorconfig` | Yes |
| Rust workspace, API, database, contracts, sign-in, containers, native shells | No, there is no backend or app |
| `apps/` and `packages/` folders | No, one site at the root is simpler |
| Biome, Husky | No, there are only a few small scripts. CI runs every check |

## Consequences

- The site makes no request to anyone but its own host. Fonts are bundled.
- Astro and Starlight release often. Dependabot proposes updates and CI builds
  the site with them.
