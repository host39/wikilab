# Development

```sh
pnpm install
pnpm dev      # http://localhost:4321/wikilab/
pnpm check    # everything CI runs
```

Needs Node 22 and pnpm (`corepack enable`).

## Layout

| Path | What it is |
| --- | --- |
| `src/content/docs/` | The pages. The folder is the address |
| `src/content.config.ts` | The fields a tool page has |
| `src/components/` | The parts of a tool page that come from those fields |
| `src/data/performance.json` | The performance baseline of the owner's own apps |
| `src/styles/theme.css` | Brand colors, from `docs/brand/colors` |
| `astro.config.mjs` | Navigation and site settings |
| `scripts/` | Content rules and the link check |
| `public/` | Copies of the icons and the banner in `docs/brand` |

Link to other pages with relative addresses, such as `../ente/`. The site lives
under `/wikilab/`, so an address that starts with `/` breaks.

## Add a Tool

1. Copy a page in `src/content/docs/tools/<group>/` and change the fields under
   `tool`. `infraflow` is the folder in
   [host39/infraflow](https://github.com/host39/infraflow) that sets it up.
2. Keep the five sections. Link specific facts to their source.
3. Leave `measurements` and `verdict` out. The page then says that they are
   missing.

## Add a Measurement

Only numbers that somebody measured, with a method that others can repeat.

```yaml
tool:
  measurements:
    - date: 2026-01-31
      version: "1.2.3"
      hardware: 4 cores, 8 GB, SSD
      what: Memory when idle
      value: 210 MB
      method: https://example.com/how-it-was-measured
```

## Add One of the Owner's Own Apps

The repository must be public. Put the page in `src/content/docs/tools/apps/`
and leave `infraflow` out. When the app is part of the performance baseline, add
its numbers to `src/data/performance.json` and name it on the page. The tables
on the page and on `about/performance-baseline` come from that file.

```yaml
tool:
  baseline: taskies
  notMeasured: [The Android app. It needs a phone or an emulator.]
```

After a new run, replace the whole file, so that all numbers come from one
machine. Then check the totals and the machine named on
`about/performance-baseline`.

## Add a Verdict

Only the owner writes one. AI may fix its spelling, never its opinion.

```yaml
tool:
  verdict:
    date: 2026-01-31
    usedFor: two years
    summary: One or two sentences.
    pros: [What works well]
    cons: [What does not]
```

## Publishing

A push to `main` publishes to <https://host39.github.io/wikilab/> with
`.github/workflows/pages.yml`. In the repository settings, Pages must use
**GitHub Actions** as its source.
