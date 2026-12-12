"""Build the wikilab brand kit (Field notebook mark) from one geometry.

Usage: python3 -I build_kit.py KITDIR OUTFIT_TTF INTER_MEDIUM_OTF INTER_REGULAR_OTF
Writes logo/svg, logo/png, icons, social and colors under KITDIR. All text is outlined.
Needs: fonttools, uharfbuzz, cairosvg, pillow.
"""
import sys, os, json
import uharfbuzz as hb
import cairosvg
from PIL import Image
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

KIT, OUTFIT, INTER_M, INTER_R = sys.argv[1:5]
for d in ("logo/svg", "logo/png", "icons", "social", "colors"):
    os.makedirs(os.path.join(KIT, d), exist_ok=True)

INK, PAPER, EMBER, SAGE, MIST = "#23303A", "#F7F5F0", "#E07A5F", "#6FA287", "#DCE3E8"
ACC, ACC_D, NIGHT, MUTED, MUTED_D, INK2 = "#3D6B55", "#8EC3A7", "#1B242C", "#5B6670", "#A9B4BD", "#3A4955"
TILE_R = 128          # a quarter of the width, as on the Host39 Badge
DOT = (423, 89, 30)   # the Host39 power dot, same place as on the Badge


def rr(x, y, w, h, r):
    return (f"M{x+r:g} {y:g}H{x+w-r:g}A{r:g} {r:g} 0 0 1 {x+w:g} {y+r:g}V{y+h-r:g}A{r:g} {r:g} 0 0 1 {x+w-r:g} {y+h:g}"
            f"H{x+r:g}A{r:g} {r:g} 0 0 1 {x:g} {y+h-r:g}V{y+r:g}A{r:g} {r:g} 0 0 1 {x+r:g} {y:g}Z")


# ---------- the mark: a field notebook closed with a sage band ----------
def notebook(cover, spine, band, label, ribbon=True):
    s = [f'<rect x="150" y="104" width="212" height="304" rx="24" fill="{cover}"/>',
         f'<path d="M174 104H184V408H174A24 24 0 0 1 150 384V128A24 24 0 0 1 174 104Z" fill="{spine}"/>',
         f'<rect x="306" y="104" width="20" height="304" fill="{band}"/>',
         f'<rect x="206" y="168" width="78" height="44" rx="8" fill="none" stroke="{label}" stroke-width="8"/>',
         f'<path d="M222 190H268" stroke="{label}" stroke-width="8" stroke-linecap="round"/>']
    if ribbon:
        s.append(f'<path d="M240 408V444L254 432L268 444V408Z" fill="{band}"/>')
    return "".join(s)


def notebook_mono(col):
    # one colour: cover with the spine seam, the band edges and the label cut out
    cut = (rr(184, 104, 8, 304, 0) + rr(298, 104, 8, 304, 0) + rr(326, 104, 8, 304, 0)
           + rr(202, 164, 86, 52, 11) + rr(210, 172, 70, 36, 5) + rr(218, 186, 54, 8, 4))
    return (f'<path fill-rule="evenodd" fill="{col}" d="{rr(150, 104, 212, 304, 24)}{cut}"/>'
            f'<path d="M240 408V444L254 432L268 444V408Z" fill="{col}"/>')


# Favicon form: bigger book, thicker band, no label detail, so it holds at 16 px.
def notebook_fav():
    return (f'<rect x="118" y="80" width="276" height="360" rx="34" fill="{PAPER}"/>'
            f'<path d="M152 80H166V440H152A34 34 0 0 1 118 406V114A34 34 0 0 1 152 80Z" fill="{MIST}"/>'
            f'<rect x="306" y="80" width="40" height="360" fill="{SAGE}"/>'
            f'<rect x="198" y="168" width="84" height="22" rx="11" fill="{INK}"/>')


def tile(fill):
    return f'<rect width="512" height="512" rx="{TILE_R}" fill="{fill}"/>'


def dot(scale=1.0, col=EMBER):
    x, y, r = DOT
    return f'<circle cx="{x}" cy="{y}" r="{r*scale:g}" fill="{col}"/>'


def svg(body, vb="0 0 512 512", w=512, h=512, title="wikilab"):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:g}" height="{h:g}" viewBox="{vb}" '
            f'role="img" aria-label="{title}"><title>{title}</title>{body}</svg>\n')


ICON = tile(INK) + notebook(PAPER, MIST, SAGE, INK) + dot()
ICON_LIGHT = (tile(PAPER) + f'<rect x="1" y="1" width="510" height="510" rx="{TILE_R-1}" fill="none" stroke="{MIST}" stroke-width="2"/>'
              + notebook(INK, INK2, SAGE, PAPER) + dot())


def scaled(body, k):
    return f'<g transform="translate(256 256) scale({k}) translate(-256 -256)">{body}</g>'


INNER = notebook(PAPER, MIST, SAGE, INK) + dot()
files = {
    "wikilab-icon": svg(ICON),
    "wikilab-icon-light": svg(ICON_LIGHT),
    "wikilab-icon-mono": svg(notebook_mono(INK) + dot(col=INK)),
    "wikilab-icon-mono-white": svg(notebook_mono(PAPER) + dot(col=PAPER)),
    "wikilab-favicon": svg(tile(INK) + notebook_fav() + dot(1.5)),
    "wikilab-maskable": svg(f'<rect width="512" height="512" fill="{INK}"/>' + scaled(INNER, 0.76)),
    "wikilab-avatar": svg(f'<rect width="512" height="512" fill="{INK}"/>' + scaled(INNER, 0.72)),
}


# ---------- text to outlines ----------
def outline(text, path, size, wght=None):
    face = hb.Face(hb.Blob.from_file_path(path))
    font = hb.Font(face)
    if wght:
        font.set_variations({"wght": wght})
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(font, buf, {"kern": True, "liga": True})
    tt = TTFont(path)
    upm = tt["head"].unitsPerEm
    gs = tt.getGlyphSet(location={"wght": wght} if wght else None)
    order = tt.getGlyphOrder()
    k, x, ds, bp = size / upm, 0, [], BoundsPen(None)
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        name = order[info.codepoint]
        t = (k, 0, 0, -k, x + pos.x_offset * k, -pos.y_offset * k)
        pen = SVGPathPen(gs, lambda v: f"{v:.2f}".rstrip("0").rstrip("."))
        gs[name].draw(TransformPen(pen, t))
        bp.glyphSet = gs
        gs[name].draw(TransformPen(bp, t))
        ds.append(pen.getCommands())
        x += pos.x_advance * k
    return " ".join(ds), x, bp.bounds


def word(size):
    d1, w1, b1 = outline("wiki", OUTFIT, size, 600)
    d2, w2, b2 = outline("lab", OUTFIT, size, 600)
    return d1, d2, w1, w1 + w2, min(b1[1], b2[1])


def word_g(size, x, base, wc, lc):
    d1, d2, w1, W, top = word(size)
    return (f'<g transform="translate({x:.2f} {base:.2f})"><path d="{d1}" fill="{wc}"/>'
            f'<g transform="translate({w1:.2f} 0)"><path d="{d2}" fill="{lc}"/></g></g>'), W, -top


for name, wc, lc in (("wikilab-wordmark", INK, ACC), ("wikilab-wordmark-white", PAPER, ACC_D)):
    g, W, th = word_g(96, 4, 0, wc, lc)
    g = g.replace("translate(4.00 0.00)", f"translate(4 {th + 2:.2f})")
    files[name] = svg(g, f"0 0 {W + 8:.0f} {th + 26:.0f}", W + 8, th + 26)

S = 104 / 512
for name, dark in (("wikilab-lockup", False), ("wikilab-lockup-white", True)):
    wc, lc = (PAPER, ACC_D) if dark else (INK, ACC)
    icon = f'<g transform="scale({S:.5f})">{ICON_LIGHT if dark else ICON}</g>'
    _, _, _, W, top = word(66)
    g, W, th = word_g(66, 128, 52 + (-top) / 2, wc, lc)
    files[name] = svg(icon + g, f"0 0 {128 + W + 4:.0f} 104", 128 + W + 4, 104)

for n, t in files.items():
    with open(f"{KIT}/logo/svg/{n}.svg", "w") as f:
        f.write(t)

# ---------- social banner 1280x640, after the Host39 org banner ----------
dots = "".join(f'<circle cx="{x}" cy="{y}" r="1.6" fill="{MIST}"/>' for x in range(20, 1280, 30) for y in range(20, 640, 30))
g, W, th = word_g(150, 112, 290, INK, ACC)
tag1, _, _ = outline("The complete, thorough guide to how", INTER_R, 27)
tag2, _, _ = outline("this homelab is built and run.", INTER_R, 27)
url, _, _ = outline("github.com/host39/wikilab", INTER_M, 21)
banner = (f'<rect width="1280" height="640" fill="{PAPER}"/>{dots}{g}'
          f'<g transform="translate(112 362)"><path d="{tag1}" fill="{INK2}"/></g>'
          f'<g transform="translate(112 402)"><path d="{tag2}" fill="{INK2}"/></g>'
          f'<circle cx="117" cy="446" r="5" fill="{SAGE}"/><g transform="translate(134 453)"><path d="{url}" fill="{MUTED}"/></g>'
          f'<g transform="translate(850 172) scale({296/512})">{ICON}</g>')
with open(f"{KIT}/social/banner-1280x640.svg", "w") as f:
    f.write(svg(banner, "0 0 1280 640", 1280, 640, "wikilab"))

# ---------- rasters ----------
def png(src, dst, w=None, h=None, scale=None):
    kw = {"output_width": w, "output_height": h} if w else {"scale": scale}
    cairosvg.svg2png(url=src, write_to=dst, **kw)


L = f"{KIT}/logo/svg"
for s in (16, 32, 48):
    png(f"{L}/wikilab-favicon.svg", f"{KIT}/icons/icon-{s}.png", s, s)
for s in (64, 128, 256, 512, 1024):
    png(f"{L}/wikilab-icon.svg", f"{KIT}/icons/icon-{s}.png", s, s)
png(f"{L}/wikilab-maskable.svg", f"{KIT}/icons/maskable-512.png", 512, 512)
png(f"{L}/wikilab-maskable.svg", f"{KIT}/icons/maskable-192.png", 192, 192)
png(f"{L}/wikilab-maskable.svg", f"{KIT}/icons/apple-touch-icon-180.png", 180, 180)
png(f"{L}/wikilab-icon.svg", f"{KIT}/icons/android-chrome-192.png", 192, 192)
png(f"{L}/wikilab-icon.svg", f"{KIT}/icons/android-chrome-512.png", 512, 512)
with open(f"{L}/wikilab-favicon.svg") as a, open(f"{KIT}/icons/favicon.svg", "w") as b:
    b.write(a.read())
Image.open(f"{KIT}/icons/icon-48.png").save(f"{KIT}/icons/favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
for n in ("wikilab-icon", "wikilab-icon-light", "wikilab-icon-mono", "wikilab-icon-mono-white"):
    png(f"{L}/{n}.svg", f"{KIT}/logo/png/{n}-512.png", 512, 512)
for n in ("wikilab-wordmark", "wikilab-wordmark-white", "wikilab-lockup", "wikilab-lockup-white"):
    png(f"{L}/{n}.svg", f"{KIT}/logo/png/{n}.png", scale=4)
png(f"{L}/wikilab-avatar.svg", f"{KIT}/social/github-avatar-500.png", 500, 500)
png(f"{KIT}/social/banner-1280x640.svg", f"{KIT}/social/banner-1280x640.png", 1280, 640)

# ---------- colours ----------
tokens = {
    "brand": {"ink": "#23303A", "paper": "#F7F5F0", "ember": "#E07A5F", "sage": "#6FA287", "mist": "#DCE3E8"},
    "light": {"accent": "#3D6B55", "accent-hover": "#2F5644", "on-accent": "#F7F5F0", "accent-soft": "#E7EFE9",
              "bg": "#F7F5F0", "surface": "#FFFFFF", "fg": "#23303A", "muted": "#5B6670", "line": "#DCE3E8",
              "code-bg": "#EEF1F3", "note-bg": "#EEF2F5", "caution-bg": "#FBEAE4", "caution-fg": "#9E4A30"},
    "dark": {"accent": "#8EC3A7", "accent-hover": "#A6D3BA", "on-accent": "#1B242C", "accent-soft": "#24352D",
             "bg": "#1B242C", "surface": "#23303A", "fg": "#E8E4DC", "muted": "#A9B4BD", "line": "#33414D",
             "code-bg": "#151D24", "note-bg": "#26323C", "caution-bg": "#3A2B27", "caution-fg": "#F0937A"},
    "font": {"heading": "Outfit", "body": "Inter", "mono": "JetBrains Mono"},
}
with open(f"{KIT}/colors/tokens.json", "w") as f:
    json.dump(tokens, f, indent=2)
sw = [("Ink", "#23303A"), ("Paper", "#F7F5F0"), ("Lab sage", "#3D6B55"), ("Lab sage dark", "#8EC3A7"),
      ("Sage", "#6FA287"), ("Ember", "#E07A5F"), ("Mist", "#DCE3E8"), ("Night", "#1B242C")]
body = f'<rect width="1200" height="420" fill="{PAPER}"/>'
for i, (n, h) in enumerate(sw):
    x, y = 40 + (i % 4) * 285, 30 + (i // 4) * 195
    dn, _, _ = outline(n, INTER_M, 18)
    dh, _, _ = outline(h, INTER_R, 16)
    body += (f'<rect x="{x}" y="{y}" width="265" height="110" rx="14" fill="{h}" stroke="{MIST}" stroke-width="2"/>'
             f'<g transform="translate({x+2} {y+140})"><path d="{dn}" fill="{INK}"/></g>'
             f'<g transform="translate({x+2} {y+164})"><path d="{dh}" fill="{MUTED}"/></g>')
with open("/tmp/palette.svg", "w") as f:
    f.write(svg(body, "0 0 1200 420", 1200, 420, "wikilab palette"))
png("/tmp/palette.svg", f"{KIT}/colors/palette.png", 1200, 420)
print("ok")
