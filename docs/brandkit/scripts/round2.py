import sys, os
OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True)
INK,PAPER,EMBER,SAGE,MIST="#23303A","#F7F5F0","#E07A5F","#6FA287","#DCE3E8"
T=f'<rect width="512" height="512" rx="128" fill="{INK}"/>'
DOT=f'<circle cx="423" cy="89" r="30" fill="{EMBER}"/>'
def svg(b,t): return f'<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512" role="img" aria-label="{t}"><title>{t}</title>{T}{b}{DOT}</svg>\n'
def w(n,b,t): open(f"{OUT}/{n}.svg","w").write(svg(b,t))

# 7 Lighthouse: a guide that lights the way
def tx(y): # tower half-width at y (from 206 to 404)
    return 26+ (y-206)/(404-206)*(40-26)
st=lambda a,b: f'<path d="M{256-tx(a):.1f} {a}H{256+tx(a):.1f}L{256+tx(b):.1f} {b}H{256-tx(b):.1f}Z" fill="{INK}"/>'
b=(f'<path d="M282 168L420 120V222Z" fill="{SAGE}" opacity=".9"/><path d="M230 168L92 120V222Z" fill="{SAGE}" opacity=".9"/>'
   f'<path d="M230 206H282L296 404H216Z" fill="{PAPER}"/>'+st(250,280)+st(320,350)+
   f'<rect x="212" y="192" width="88" height="16" rx="5" fill="{PAPER}"/><rect x="232" y="146" width="48" height="48" rx="6" fill="{PAPER}"/>'
   f'<rect x="242" y="156" width="28" height="30" rx="4" fill="{SAGE}"/><path d="M222 150L256 112L290 150Z" fill="{PAPER}" stroke="{PAPER}" stroke-width="8" stroke-linejoin="round"/>'
   f'<rect x="140" y="400" width="232" height="18" rx="9" fill="{PAPER}"/>')
w("r2-7-lighthouse",b,"Lighthouse")

# 8 Folded map: how the lab is laid out, with your route through it
xs=[112,184,256,328,400]; tops=[164,140,164,140,164]; bots=[388,364,388,364,388]
b=""
for i in range(4):
    c=PAPER if i%2==0 else MIST
    b+=f'<path d="M{xs[i]} {tops[i]}L{xs[i+1]} {tops[i+1]}V{bots[i+1]}L{xs[i]} {bots[i]}Z" fill="{c}"/>'
b+=f'<path d="M140 340C180 300 210 330 236 290S300 250 330 232" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round" stroke-dasharray="1 24"/>'
b+=f'<path d="M336 262C336 262 300 222 300 196A36 36 0 0 1 372 196C372 222 336 262 336 262Z" fill="{SAGE}"/><circle cx="336" cy="196" r="13" fill="{INK}"/>'
b+=f'<circle cx="140" cy="340" r="13" fill="{INK}"/>'
w("r2-8-folded-map",b,"Folded map")

# 9 Field notebook: the lab's notebook, closed with a sage band
b=(f'<rect x="150" y="104" width="212" height="304" rx="24" fill="{PAPER}"/>'
   f'<rect x="150" y="104" width="34" height="304" rx="14" fill="{MIST}"/>'
   f'<rect x="306" y="104" width="20" height="304" fill="{SAGE}"/>'
   f'<rect x="206" y="168" width="78" height="44" rx="8" fill="none" stroke="{INK}" stroke-width="8"/>'
   f'<path d="M222 190H268" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>'
   f'<path d="M240 408V444L254 432L268 444V408Z" fill="{SAGE}"/>')
w("r2-9-field-notebook",b,"Field notebook")

# 10 Lab flask: notes in the flask, ruled like a page
b=(f'<path d="M226 110H286" stroke="{PAPER}" stroke-width="22" stroke-linecap="round"/>'
   f'<path d="M236 118V214L150 370Q136 404 174 404H338Q376 404 362 370L276 214V118Z" fill="{PAPER}"/>'
   f'<clipPath id="f"><path d="M236 118V214L150 370Q136 404 174 404H338Q376 404 362 370L276 214V118Z"/></clipPath>'
   f'<g clip-path="url(#f)"><rect x="120" y="282" width="272" height="140" fill="{SAGE}"/>'
   f'<path d="M190 322H322M176 356H336" stroke="{PAPER}" stroke-width="10" stroke-linecap="round"/></g>')
w("r2-10-lab-flask",b,"Lab flask")

# 11 Bookshelf: four books and one server blade on the same shelf
books=[(132,168,46,PAPER),(184,140,40,MIST),(290,160,42,SAGE),(338,190,40,PAPER)]
b="".join(f'<rect x="{x}" y="{y}" width="{wd}" height="{392-y}" rx="8" fill="{c}"/>' for x,y,wd,c in books)
b+=f'<rect x="230" y="120" width="54" height="272" rx="8" fill="{PAPER}"/>'
for y in (140,186,232,278,324):
    b+=f'<rect x="240" y="{y}" width="34" height="34" rx="5" fill="{INK}"/><circle cx="251" cy="{y+17}" r="5" fill="{SAGE}"/>'
b+=f'<path d="M144 214H166M196 190H212M350 240H366" stroke="{INK}" stroke-width="7" stroke-linecap="round" opacity=".5"/>'
b+=f'<rect x="112" y="392" width="288" height="18" rx="9" fill="{PAPER}"/>'
w("r2-11-bookshelf",b,"Bookshelf")

# 12 Compass: find your way around the lab
b=(f'<circle cx="256" cy="262" r="142" fill="none" stroke="{PAPER}" stroke-width="22"/>'
   + "".join(f'<path d="M256 {y}V{y+22}" stroke="{PAPER}" stroke-width="12" stroke-linecap="round" transform="rotate({a} 256 262)"/>' for a,y in ((0,140),(90,140),(180,140),(270,140)))+
   f'<path d="M256 162L292 262H220Z" fill="{SAGE}"/><path d="M256 362L292 262H220Z" fill="{PAPER}"/><circle cx="256" cy="262" r="14" fill="{INK}"/>')
w("r2-12-compass",b,"Compass")
