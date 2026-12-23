# CLAUDE.md

Before starting a substantial task, check the current [DotMCP development working agreement](https://github.com/atb00ker/dotmcp/blob/main/development/CLAUDE.md) and its linked rules and skills on the default branch. Follow the guidance relevant to the task alongside the user’s latest instructions and this repository’s instructions. If DotMCP is unavailable, use the owner’s reviewed brief and local guidance, and report the access limitation.

wikilab is a public, static documentation site about homelabs, built with Astro Starlight ([ADR 001](docs/adr/001-static-site-with-starlight.md)). [docs/dev.md](docs/dev.md) covers the layout and how to add a tool, a measurement or a verdict. [docs/product](docs/product/) holds the idea, the requirements and what is covered. Run `pnpm check` before you push.

## Content Rules

- **Never invent an opinion or a number.** `verdict` is written by the owner only. `measurements` holds measured results with a public method, never estimates or makers' claims. Leave them out when they do not exist.
- Tools come from the public [host39/infraflow](https://github.com/host39/infraflow), and from the owner's own public repositories (`tools/apps/`). Never name a private repository, a real host, address, domain or person, or a tool that is only used privately.
- Check a fact in the maker's documentation, the app's repository or infraflow before writing it, and link specific claims to that source. Avoid versions and prices, which go stale.
- Write for a beginner, in short sentences. No em-dashes and no lead-in phrase that ends in a colon. "homelab" is one word, "wikilab" and "infraflow" are lowercase in running text, and headings use title case.
- Tool pages keep the five sections that `scripts/check-content.mjs` checks.
- The site loads nothing from other hosts.
