"""Build the wikilab brand kit (tall notebook mark) from one geometry.

Usage: python3 -I build_kit.py KITDIR
Writes logo/svg, logo/png, icons and social under KITDIR. The lettering is already outlined
in the committed wordmark, lockup and banner SVGs and is reused, so no fonts are needed.
Needs: cairosvg, pillow.
"""
import io, os, re, sys
import cairosvg
from PIL import Image

KIT = sys.argv[1]
INK, PAPER = "#23303A", "#F7F5F0"
COVER, SPINE, RIBBON, WHITE = "#3AA9E8", "#2487C2", "#F0642F", "#FFFFFF"
NAVY, TILE = "#1F3A5F", "#EAF6FD"
ACC, ACC_D = "#1B6FA8", "#6CC0EE"
for d in ("logo/svg", "logo/png", "icons", "social"):
    os.makedirs(os.path.join(KIT, d), exist_ok=True)


def read(name):
    with open(os.path.join(KIT, name)) as f:
        return re.sub(r"<metadata>.*?</metadata>", "", f.read(), flags=re.S).replace(' xmlns:c2pa="http://c2pa.org/manifest"', "")


def write(name, text):
    with open(os.path.join(KIT, name), "w") as f:
        f.write(text)


def svg(body, vb="0 0 512 512", w=512, h=512):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:g}" height="{h:g}" viewBox="{vb}" '
            f'role="img" aria-label="wikilab"><title>wikilab</title>{body}</svg>\n')


# ---------- the mark: a tall notebook with a label and a ribbon over the cover ----------
BOOK = "M147 48H365A36 36 0 0 1 401 84V428A36 36 0 0 1 365 464H147A36 36 0 0 1 111 428V84A36 36 0 0 1 147 48Z"
SPINE_D = "M147 48H153V464H147A36 36 0 0 1 111 428V84A36 36 0 0 1 147 48Z"
RIB = "M315 48H363V248L339 222L315 248Z"
LABEL = ('<rect x="179" y="122" width="116" height="68" rx="13" fill="none" stroke="{c}" stroke-width="14"/>'
         '<path d="M207 156H267" stroke="{c}" stroke-width="14" stroke-linecap="round"/>')
MARK = (f'<path d="{BOOK}" fill="{COVER}"/><path d="{SPINE_D}" fill="{SPINE}"/>'
        + LABEL.format(c=WHITE) + f'<path d="{RIB}" fill="{RIBBON}"/>')


def rr(x, y, w, h, r):
    return (f"M{x+r} {y}H{x+w-r}A{r} {r} 0 0 1 {x+w} {y+r}V{y+h-r}A{r} {r} 0 0 1 {x+w-r} {y+h}"
            f"H{x+r}A{r} {r} 0 0 1 {x} {y+h-r}V{y+r}A{r} {r} 0 0 1 {x+r} {y}Z")


def mono(col):
    """One colour: the label, ribbon outline and spine seam are holes in the cover."""
    holes = ("M153 48H165V464H153Z" + rr(172, 115, 130, 82, 20) + rr(186, 129, 102, 54, 6) + rr(200, 149, 74, 14, 7)
             + "M303 48H375V268L339 235L303 268Z")
    return f'<path fill-rule="evenodd" fill="{col}" d="{BOOK}{holes}"/><path d="{RIB}" fill="{col}"/>'


# Small sizes: a wider book and ribbon and no label, so it holds at 16 px.
FAV = (f'<rect x="88" y="24" width="336" height="464" rx="56" fill="{COVER}"/>'
       f'<path d="M144 24H164V488H144A56 56 0 0 1 88 432V80A56 56 0 0 1 144 24Z" fill="{SPINE}"/>'
       f'<path d="M282 24H370V300L326 256L282 300Z" fill="{RIBBON}"/>')


def scaled(body, k):
    return f'<g transform="translate(256 256) scale({k}) translate(-256 -256)">{body}</g>'


# wording for the banner and lockups is read before anything is overwritten
word = read("logo/svg/wikilab-wordmark.svg")
lock = read("logo/svg/wikilab-lockup.svg")
banner = read("social/banner-1280x640.svg")

files = {
    "wikilab-icon": svg(MARK),
    "wikilab-icon-light": svg(MARK),
    "wikilab-mark": svg(MARK, "101 38 310 436", 310, 436),
    "wikilab-icon-square": svg(f'<rect width="512" height="512" rx="128" fill="{TILE}"/>' + scaled(MARK, 0.9)),
    "wikilab-icon-mono": svg(mono(NAVY)),
    "wikilab-icon-mono-white": svg(mono(PAPER)),
    "wikilab-favicon": svg(FAV),
    "wikilab-maskable": svg(f'<rect width="512" height="512" fill="{TILE}"/>' + scaled(MARK, 0.74)),
    "wikilab-avatar": svg(f'<rect width="512" height="512" fill="{TILE}"/>' + scaled(MARK, 0.72)),
}

# wordmark: two outlined paths, "wiki" and "lab"
for name, cols in (("wikilab-wordmark", (INK, ACC)), ("wikilab-wordmark-white", (PAPER, ACC_D))):
    it = iter(cols)
    files[name] = re.sub(r'(<path [^>]*?fill=")#[0-9A-Fa-f]{6}', lambda m: m.group(1) + next(it), word)

# lockup: the mark in a 104 px box, then the outlined word
head = lock[:lock.index("<title>")]
tail = lock[lock.index('<g transform="translate(128'):]
for name, cols in (("wikilab-lockup", (INK, ACC)), ("wikilab-lockup-white", (PAPER, ACC_D))):
    it = iter(cols)
    words = re.sub(r'(<path [^>]*?fill=")#[0-9A-Fa-f]{6}', lambda m: m.group(1) + next(it), tail)
    files[name] = head + f'<title>wikilab</title><g transform="scale({104/512:.5f})">{MARK}</g>' + words

for n, t in files.items():
    write(f"logo/svg/{n}.svg", t)

# social banner: keep the outlined words, replace the icon on the right
new_icon = f'<g transform="translate(850 172) scale(0.578125)">{MARK}</g>'
start = banner.index('<g transform="translate(850 172)')
banner = banner[:start] + new_icon + "</svg>\n"
banner = banner.replace("#3D6B55", ACC).replace("#6FA287", RIBBON)
write("social/banner-1280x640.svg", banner)


def png(src, dst, w=None, h=None, scale=None):
    kw = {"output_width": w, "output_height": h} if w else {"scale": scale}
    cairosvg.svg2png(url=os.path.join(KIT, src), write_to=os.path.join(KIT, dst), **kw)


L = "logo/svg"
for s in (16, 32, 48):
    png(f"{L}/wikilab-favicon.svg", f"icons/icon-{s}.png", s, s)
for s in (64, 128, 256, 512, 1024):
    png(f"{L}/wikilab-icon.svg", f"icons/icon-{s}.png", s, s)
for s in (192, 512):
    png(f"{L}/wikilab-maskable.svg", f"icons/maskable-{s}.png", s, s)
    png(f"{L}/wikilab-icon-square.svg", f"icons/android-chrome-{s}.png", s, s)
png(f"{L}/wikilab-maskable.svg", "icons/apple-touch-icon-180.png", 180, 180)
write("icons/favicon.svg", files["wikilab-favicon"])
Image.open(os.path.join(KIT, "icons/icon-48.png")).save(os.path.join(KIT, "icons/favicon.ico"), sizes=[(16, 16), (32, 32), (48, 48)])
for n in ("wikilab-icon", "wikilab-icon-light", "wikilab-icon-square", "wikilab-icon-mono", "wikilab-icon-mono-white"):
    png(f"{L}/{n}.svg", f"logo/png/{n}-512.png", 512, 512)
for n in ("wikilab-mark", "wikilab-wordmark", "wikilab-wordmark-white", "wikilab-lockup", "wikilab-lockup-white"):
    png(f"{L}/{n}.svg", f"logo/png/{n}.png", scale=4 if "mark" != n[-4:] or "word" in n else 2)
png(f"{L}/wikilab-avatar.svg", "social/github-avatar-500.png", 500, 500)
png("social/banner-1280x640.svg", "social/banner-1280x640.png", 1280, 640)
print("ok")
