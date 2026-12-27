# wikilab Brand Kit

The brand for **wikilab**, a community-maintained getting-started guide to homelabs. It uses the Host39 Ink, Paper, Outfit and Inter, with its own blue and orange.

## Logo

The mark is a tall notebook: a blue cover with a darker spine, a white label and an orange ribbon hanging over the cover. The mark on its own is the main logo. The square version is for places that only accept a square.

- `logo/svg` and `logo/png`:
  - `wikilab-icon`: the main logo, centred on a transparent square canvas. Use it in the README and on pages.
  - `wikilab-icon-light`: the same mark, for the places that ask for the light variant.
  - `wikilab-mark`: the mark cropped to its own tall shape.
  - `wikilab-icon-square`: the mark inside a pale blue square.
  - `wikilab-icon-mono` / `-mono-white`: one colour, with the label and ribbon outline cut out.
  - `wikilab-favicon`: the small-size form (wider book, no label) for 48 px and below.
  - `wikilab-maskable`: full-bleed square for PWA and Android.
  - `wikilab-avatar`: full-bleed square for GitHub's round crop.
  - `wikilab-wordmark`: "wikilab" in Outfit SemiBold with "lab" in Lab blue.
  - `wikilab-lockup`: mark and wordmark, 104 px tall.
  - Files ending in `-white` are for dark backgrounds.
- `icons`: `icon-16` to `icon-1024` (16 to 48 use the favicon form), `favicon.ico`, `favicon.svg`, `apple-touch-icon-180`, `android-chrome-192` and `-512`, `maskable-192` and `-512`.
- `social`: `github-avatar-500.png` (repo or org picture) and `banner-1280x640` (repo social preview).
- `colors`: `wikilab-tokens.css` (light and dark CSS variables), `tokens.json`, `palette.png`.

## Colors

| Name | Light | Dark | Use |
| --- | --- | --- | --- |
| Lab blue | #1B6FA8 | #6CC0EE | Links, buttons, focus, "lab" in the wordmark |
| Lab blue hover | #155A89 | #A9DBF5 | Hover and pressed |
| Background | #F7F5F0 | #1B242C | Page |
| Surface | #FFFFFF | #23303A | Cards, sidebar |
| Text | #23303A | #E8E4DC | Body |
| Muted | #5B6670 | #A9B4BD | Captions, meta |

The logo colours are cover `#3AA9E8`, spine `#2487C2`, ribbon `#F0642F` and square `#EAF6FD`. Do not use them for small text on light backgrounds.

## Quick Use

Repo social preview: Settings, General, Social preview, upload `social/banner-1280x640.png`.

## Fonts

Outfit 600 for headings and the wordmark, Inter for body text, JetBrains Mono for code.

## Rules

- The name is lowercase "wikilab", in running text too. The org is "Host39".
- Clear space around the mark is a quarter of its width. Smallest sizes are 16 px for the icon (favicon form below 64 px) and 120 px wide for the lockup.
- Don't stretch, rotate, recolour, outline, or add shadows or gradients.

`scripts/build_kit.py` writes the logos, icons and banner from one geometry (needs cairosvg and pillow).

## Branding Permissions

See [BRANDING.md](../../BRANDING.md) for logo and icon reuse, including in forks.
