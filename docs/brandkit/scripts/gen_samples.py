import sys, base64, html
D, OUT = sys.argv[1], sys.argv[2]
def uri(rel): return "data:image/svg+xml;base64,"+base64.b64encode(open(f"{D}/{rel}","rb").read()).decode()
S=[("options/option-a-rack-book.svg","Rack book","An open book: rack units with status lights on the left page, the write-up on the right. Says both guide and homelab.",True),
("options/option-b-rack-page.svg","Rack page","One page with a folded corner whose lines are rack units. Closer to a single note than a whole guide.",False),
("options/option-c-wiki-link.svg","Wiki link","The [[ ]] that links wiki pages, around a sage node. Sharpest at 16 px, but says nothing about the lab.",False),
("options/option-d-monogram.svg","Monogram","A lowercase w in Outfit over a sage status bar. Quiet and typographic, needs the name beside it to mean much.",False),
("options/option-e-bookmarked-rack.svg","Bookmarked rack","A server rack with a sage bookmark ribbon: the lab, with your place kept. Strongest homelab cue.",False),
("options/option-f-terminal-page.svg","Terminal page","A page that opens with a shell prompt, for a guide full of commands. Reads as docs for developers.",False)]
cards="".join(f'''<article class="c{' pick' if p else ''}"><div class="num">{i}</div>
<div class="row"><img class="big" src="{uri(f)}" alt="{n}"><div class="dk"><img class="mid" src="{uri(f)}" alt=""><span class="wm">wiki<i>lab</i></span></div></div>
<div class="sm"><img src="{uri(f)}" alt="" width="48"><img src="{uri(f)}" alt="" width="32"><img src="{uri(f)}" alt="" width="16"><span>48, 32, 16 px</span></div>
<h2>{n}{' <span class=tag>My pick</span>' if p else ''}</h2><p>{html.escape(t)}</p></article>''' for i,(f,n,t,p) in enumerate(S,1))
page=open(sys.argv[3]).read().replace("{{CARDS}}",cards)
open(OUT,"w").write(page); print(len(page))
