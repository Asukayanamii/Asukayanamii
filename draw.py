"""Render a self-contained SVG from the publicly visible GitHub contribution levels."""
from datetime import date, timedelta
from html.parser import HTMLParser
from pathlib import Path
import sys
from urllib.request import Request, urlopen

class Calendar(HTMLParser):
    def __init__(self):
        super().__init__()
        self.cells = {}

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'td' and 'data-date' in attrs and 'data-level' in attrs:
            d = date.fromisoformat(attrs['data-date'])
            self.cells[d] = int(attrs['data-level'])

def render(source):
    parser = Calendar()
    parser.feed(source)
    days = parser.cells
    if not (365 <= len(days) <= 367 and (max(days)-min(days)).days == len(days)-1):
        raise ValueError('Unexpected calendar. Retaining the previous drawing.')
    start = min(days) - timedelta(days=(min(days).weekday()+1)%7)
    grid = {((d-start).days//7,(d-start).days%7):v for d,v in days.items()}
    last = max(x for x,y in grid)
    def pos(x,y):
        return (28+x*20,66+y*20)
    # Sweep each column to its furthest active day. Connect columns orthogonally.
    route = [(-2,3),(-1,3)]
    for x in range(last+1):
        y = route[-1][1]
        route.append((x,y))
        active = [t for t in range(7) if grid.get((x,t))]
        if active:
            near,far = sorted([min(active),max(active)],key=lambda t:abs(t-y))
            for dest in [near,far]:
                while y!=dest:
                    y += 1 if y<dest else -1
                    route.append((x,y))
    route.extend((x,route[-1][1]) for x in range(last+1,last+14))
    assert all(p in route for p,v in grid.items() if v)
    W=56+last*20
    n=len(route)
    step=.128
    duration=step*n
    phase=n//2
    colors=['#273553','#455c8c','#7e8fd4','#c7abf7','#ffb691']
    css=''.join(f'{100*i/n:.4f}%{{transform:translate({a}px,{b}px)}}' for i,(a,b) in enumerate(pos(*p) for p in route))
    out=[f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="228" viewBox="0 0 {W} 228">
<title>GitHub contributions · {min(days)} — {max(days)}</title>
<defs><linearGradient id="sky" x2="1" y2=".4"><stop stop-color="#121d37"/><stop offset="1" stop-color="#201f3c"/></linearGradient>
<clipPath id="mask"><rect x="10" y="50" width="{W-20}" height="151" rx="6"/></clipPath></defs>
<style>
text{{font:15px 'Segoe UI',sans-serif;fill:#c4cdea}}
@keyframes glide{{{css}100%{{transform:translate({W+300}px,120px)}}}}
@keyframes bite{{0%,100%{{opacity:1}} .45%,3%{{opacity:.09}} 9%{{opacity:1}}}}
@media(prefers-reduced-motion:no-preference){{
.s{{animation:glide {duration:.3f}s linear infinite}}
.b{{animation:bite {duration:.3f}s linear infinite}}
}}
</style>
<rect width="{W}" height="228" rx="20" fill="url(#sky)"/>''']
    for d in sorted(days):
        col=(d-start).days//7
        if d.day==1 and col<=last-2:
            out.append(f'<text x="{pos(col,0)[0]-6}" y="36">{d.strftime("%b")}</text>')
    out.append('<g clip-path="url(#mask)">')
    for p,v in grid.items():
        x,y=pos(*p)
        delay=(route.index(p)-phase)*step-duration if v else 0
        attrs=f' class="b" style="animation-delay:{delay:.3f}s"' if v else ''
        out.append(f'<rect x="{x-7.7:g}" y="{y-7.7:g}" width="15.4" height="15.4" rx="4" fill="{colors[v]}"{attrs}/>')
    for i in reversed(range(10)):
        x,y=pos(*route[phase-i])
        color=['#fff1ba','#ffdb93','#ffbd9e','#ffa6bd','#f2a7dd','#e3b5fa','#cbbafa','#afaef2','#93b5ee','#8cafeb'][i]
        out.append(f'<g class="s" transform="translate({x} {y})" style="animation-delay:{(i-phase)*step:.3f}s"><circle r="{9.6-i*.54:.1f}" fill="{color}"/>')
        if i==0:
            out.append('<circle r="13" fill="#ffdf91" opacity=".23"/><path stroke="#3b2648" stroke-width="3.3" stroke-linecap="round" d="M3 -3h.1M3 3h.1"/>')
        out.append('</g>')
    out.append('</g></svg>')
    return '\n'.join(out)

if __name__=='__main__':
    if len(sys.argv)>1:
        raw=Path(sys.argv[1]).read_text(encoding='utf-8')
    else:
        url='https://github.com/users/Asukayanamii/contributions'
        with urlopen(Request(url, headers={'User-Agent':'Asukayanamii-profile'}),timeout=30) as response:
            raw=response.read().decode('utf-8')
    path=Path(__file__).resolve().parent/'assets'/'calendar.svg'
    path.write_text(render(raw), encoding='utf-8', newline='\n')
