import sys, base64, html
D = sys.argv[1]
OUT = sys.argv[2]


def uri(rel):
    with open(f"{D}/{rel}", "rb") as f:
        return "data:image/svg+xml;base64," + base64.b64encode(f.read()).decode()


def b64png(rel):
    return base64.b64encode(open(f"{D}/{rel}", "rb").read()).decode()


def img(rel, alt, cls="", w=None):
    style = f' style="width:{w}px"' if w else ""
    return f'<img src="{uri(rel)}" alt="{html.escape(alt)}" class="{cls}"{style}>'


A = "logo/svg/wikilab-icon.svg"
FAV = "logo/svg/wikilab-favicon.svg"
options = [
    (A, "Field notebook", "Chosen", "The lab's own log, closed with a sage band. Use it from 64 px up: app icons, avatars, the docs site header."),
    (FAV, "Favicon form", "", "For 48 px and below: a bigger book, a wider band and a plain label bar, so it still reads in a browser tab."),
]
opt_html = "".join(
    f'<article class="opt{" pick" if tag else ""}"><div class="sizes">{img(f, n, "i128")}{img(f, n, "i48")}{img(f, n, "i32")}{img(f, n, "i16")}</div>'
    f'<h3>{n}{f" <span class=tag>{tag}</span>" if tag else ""}</h3><p>{t}</p></article>' for f, n, tag, t in options)
colors = [
    ("Ink", "#23303A", "#23303A", "Logo tile, headings and body text in light", "12.4:1 on Paper"),
    ("Paper", "#F7F5F0", "#F7F5F0", "Light background, the notebook cover", ""),
    ("Ember", "#E07A5F", "#E07A5F", "The Host39 power dot only", "shape, not text"),
    ("Host39 Sage", "#6FA287", "#6FA287", "The notebook band and ribbon in the logo", "shape, not text on light"),
    ("Lab sage", "#3D6B55", "#8EC3A7", "Links, buttons, focus ring, \"lab\" in the wordmark", "5.6:1 light, 7.9:1 dark"),
    ("Lab sage hover", "#2F5644", "#A6D3BA", "Hover and pressed", "7.6:1 and 9.5:1 with on-accent"),
    ("On accent", "#F7F5F0", "#1B242C", "Text on a Lab sage fill", "5.6:1 and 7.9:1"),
    ("Background", "#F7F5F0", "#1B242C", "Page", ""),
    ("Surface", "#FFFFFF", "#23303A", "Cards, sidebar, search", ""),
    ("Text", "#23303A", "#E8E4DC", "Body", "12.4:1 and 12.4:1"),
    ("Muted", "#5B6670", "#A9B4BD", "Captions, breadcrumbs, last edited", "5.4:1 and 7.5:1"),
    ("Line", "#DCE3E8", "#33414D", "Dividers, table rules", ""),
    ("Code", "#EEF1F3", "#151D24", "Code blocks and inline code", "11.9:1 and 13.4:1 with text"),
]
col_rows = "".join(
    f'<tr><td><b>{n}</b></td><td><span class="sw" style="background:{l}"></span><code>{l}</code></td>'
    f'<td><span class="sw" style="background:{d}"></span><code>{d}</code></td><td>{u}</td><td class=nw>{c}</td></tr>'
    for n, l, d, u, c in colors)

icons = [
    ("favicon.svg, favicon.ico (16, 32, 48)", FAV, "Browser tab. The favicon form."),
    ("icon-16, icon-32, icon-48.png", FAV, "Small UI and tray sizes, favicon form."),
    ("icon-64 to icon-1024.png", A, "Avatars, docs site logo, app listings."),
    ("apple-touch-icon-180.png", "logo/svg/wikilab-maskable.svg", "iOS home screen. Full-bleed square, iOS rounds it."),
    ("android-chrome-192, -512.png", A, "Web manifest, purpose any."),
    ("maskable-192, maskable-512.png", "logo/svg/wikilab-maskable.svg", "Web manifest, purpose maskable. Mark inside the 80% circle."),
]
icon_rows = "".join(f'<tr><td>{img(s, f, "i32")}</td><td><code>{f}</code></td><td>{u}</td></tr>' for f, s, u in icons)

head = '''<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon-180.png">
<link rel="manifest" href="/site.webmanifest">'''
manifest = '''"icons": [
  { "src": "/android-chrome-192.png", "sizes": "192x192", "type": "image/png" },
  { "src": "/android-chrome-512.png", "sizes": "512x512", "type": "image/png" },
  { "src": "/maskable-192.png", "sizes": "192x192", "type": "image/png", "purpose": "maskable" },
  { "src": "/maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable" }
],
"theme_color": "#23303A",
"background_color": "#F7F5F0"'''

files = """host39-brandkits/wikilab/
  README.md
  logo/svg/  wikilab-icon, -icon-light, -icon-mono, -icon-mono-white,
             -favicon, -maskable, -avatar, -wordmark, -wordmark-white,
             -lockup, -lockup-white
  logo/png/  the same icons at 512 px, wordmarks and lockups at 4x
  icons/     favicon.svg, favicon.ico, icon-16 to icon-1024,
             apple-touch-icon-180, android-chrome-192 and -512,
             maskable-192 and -512
  social/    github-avatar-500.png, banner-1280x640 (.png, .svg)
  colors/    wikilab-tokens.css, tokens.json, palette.png
  options/   the twelve samples from both rounds
  scripts/   build_kit.py (writes the whole kit from one geometry)"""

page = open(sys.argv[3]).read()
page = (page.replace("{{LOCKUP}}", img("logo/svg/wikilab-lockup.svg", "wikilab", "lk lk-l"))
        .replace("{{LOCKUP_D}}", img("logo/svg/wikilab-lockup-white.svg", "wikilab", "lk lk-d"))
        .replace("{{HERO}}", img(A, "wikilab icon, field notebook", "hero"))
        .replace("{{OPTIONS}}", opt_html)
        .replace("{{L1}}", img("logo/svg/wikilab-lockup.svg", "wikilab lockup"))
        .replace("{{L3}}", img("logo/svg/wikilab-lockup-white.svg", "wikilab lockup, dark"))
        .replace("{{W1}}", img("logo/svg/wikilab-wordmark.svg", "wikilab wordmark"))
        .replace("{{W2}}", img("logo/svg/wikilab-wordmark-white.svg", "wikilab wordmark, dark"))
        .replace("{{V1}}", img("logo/svg/wikilab-icon.svg", "Default icon", "i96"))
        .replace("{{V2}}", img("logo/svg/wikilab-icon-light.svg", "Light icon", "i96"))
        .replace("{{V3}}", img("logo/svg/wikilab-icon-mono.svg", "Monochrome icon", "i96"))
        .replace("{{V4}}", img("logo/svg/wikilab-favicon.svg", "Favicon", "i96"))
        .replace("{{MASK}}", img("logo/svg/wikilab-maskable.svg", "Maskable icon"))
        .replace("{{AVATAR}}", f'<img src="data:image/png;base64,{b64png("social/github-avatar-500.png")}" alt="GitHub avatar">')
        .replace("{{BANNER}}", f'<img src="data:image/png;base64,{b64png("social/banner-1280x640.png")}" alt="Social banner">')
        .replace("{{FAV16}}", img("logo/svg/wikilab-favicon.svg", "", "i16"))
        .replace("{{COLROWS}}", col_rows)
        .replace("{{ICONROWS}}", icon_rows)
        .replace("{{HEAD}}", html.escape(head))
        .replace("{{MANIFEST}}", html.escape(manifest))
        .replace("{{FILES}}", html.escape(files)))
open(OUT, "w").write(page)
print(len(page))
