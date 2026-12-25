# wikilab Brand Kit

The brand for **wikilab**, a community-maintained getting-started guide to homelabs. It sits under the Host39 org kit (`host39/.github`, `docs/brand/`): same Ink, Paper, Ember power dot, Outfit and Inter, plus one product accent, Lab sage.

## Logo

The mark is a closed field notebook: a Paper cover with a Mist spine, an empty label, a sage elastic band and a ribbon marker. It sits on the Host39 tile (corner radius a quarter of the width) with the Ember power dot in the same corner as on the Badge.

- `logo/svg` and `logo/png`:
  - `wikilab-icon`: Ink tile, Paper notebook. Default for avatars, app icons and the README.
  - `wikilab-icon-light`: Paper tile, Ink notebook, for dark backgrounds.
  - `wikilab-icon-mono` / `-mono-white`: one colour, for print, stamps and embossing.
  - `wikilab-favicon`: the small-size form (bigger book, wider band, no ribbon) for 48 px and below.
  - `wikilab-maskable`: full-bleed Ink square, mark inside the 80% safe circle, for PWA and Android.
  - `wikilab-avatar`: full-bleed square for GitHub's round crop.
  - `wikilab-wordmark`: "wikilab" in Outfit SemiBold with "lab" in Lab sage. Outlined, no fonts needed.
  - `wikilab-lockup`: icon and wordmark, 104 px tall like the Host39 lockup.
  - Files ending in `-white` are for dark backgrounds.
- `icons`: `icon-16` to `icon-1024` (16 to 48 use the favicon form), `favicon.ico` (16, 32, 48), `favicon.svg`, `apple-touch-icon-180`, `android-chrome-192` and `-512`, `maskable-192` and `-512`.
- `social`: `github-avatar-500.png` (repo or org picture) and `banner-1280x640` (repo social preview, README header).
- `colors`: `wikilab-tokens.css` (light and dark CSS variables), `tokens.json`, `palette.png`.

## Quick Use

Repo social preview: Settings, General, Social preview, upload `social/banner-1280x640.png`.

Docs site `<head>`:

```html
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon-180.png">
<link rel="manifest" href="/site.webmanifest">
```

`site.webmanifest` icons: `android-chrome-192.png` and `android-chrome-512.png` (purpose any), `maskable-192.png` and `maskable-512.png` (purpose maskable). Theme colour `#23303A`, background `#F7F5F0`.

## Colors

| Name | Light | Dark | Use |
| --- | --- | --- | --- |
| Lab sage | #3D6B55 | #8EC3A7 | Links, buttons, focus, "lab" in the wordmark (5.6:1 on Paper, 7.9:1 on #1B242C) |
| Lab sage hover | #2F5644 | #A6D3BA | Hover and pressed |
| On accent | #F7F5F0 | #1B242C | Text on a Lab sage fill |
| Background | #F7F5F0 | #1B242C | Page |
| Surface | #FFFFFF | #23303A | Cards, sidebar |
| Text | #23303A | #E8E4DC | Body (12.4:1) |
| Muted | #5B6670 | #A9B4BD | Captions, meta |
| Line | #DCE3E8 | #33414D | Dividers |
| Code | #EEF1F3 | #151D24 | Code blocks |

Host39 Sage `#6FA287` is for the logo's band and ribbon only; it is 2.7:1 on Paper, so never use it for text on light. Callout tokens (note, tip, caution) are in `wikilab-tokens.css`.

## Fonts

Outfit 600 for headings and the wordmark, Inter for body text (17 px, about 70 characters a line), JetBrains Mono for code. All free on Google Fonts.

## Rules

- The name is lowercase "wikilab", in running text too. The org is "Host39".
- Clear space around the icon is a quarter of its width. Smallest sizes: icon 16 px (favicon form below 64 px), lockup 120 px wide.
- The sage band runs top to bottom near the right edge of the cover, and the label stays empty.
- The power dot is always Ember and always in the top right corner.
- Don't stretch, rotate, recolour, outline, or add shadows or gradients.

`scripts/build_kit.py` writes every logo, icon, banner and swatch file from one geometry (needs fonttools, uharfbuzz, cairosvg, pillow and the Outfit and Inter fonts).

## Trademark

The wikilab™ name and logo are trademarks of this project. The image files in this folder carry no license, and nobody may use them for another project. See [TRADEMARKS.md](../../TRADEMARKS.md).
