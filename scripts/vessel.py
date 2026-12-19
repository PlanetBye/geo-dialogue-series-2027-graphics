import sys,os,math
sys.path.insert(0,os.path.dirname(__file__))
from optb import BLUE,TEAL,GREEN,T30,B30,G30,f
def wavepath(x0,x1,y,amp=5,per=30):
    pts=[(x,y+amp*math.sin((x-x0)/per*2*math.pi)) for x in range(int(x0),int(x1)+1,2)]
    return 'M'+' L'.join(f'{f(a)} {f(b)}' for a,b in pts)
def vessel(water=True):
    b=f'<g fill="none" stroke="{BLUE}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">'
    # mast + radar
    b+=f'<line x1="40" y1="-100" x2="40" y2="-150"/><line x1="27" y1="-136" x2="53" y2="-136"/><circle cx="40" cy="-154" r="4" fill="{T30}"/>'
    # funnel
    b+=f'<path d="M-14 -70 L-12 -102 L10 -102 L12 -70 Z" fill="#FFFFFF"/><rect x="-12.6" y="-94" width="22.6" height="8" fill="{T30}" stroke="none"/><path d="M-12.4 -94 L10.4 -94 M-12.6 -86 L10.8 -86" />'
    # superstructure
    b+=f'<rect x="-24" y="-70" width="106" height="42" rx="3" fill="#FFFFFF"/>'
    for x in (-14,6,26,46,64): b+=f'<rect x="{x}" y="-58" width="11" height="10" rx="2" fill="{B30}"/>'
    b+=f'<path d="M14 -70 L14 -100 L76 -100 L84 -70" fill="#FFFFFF"/><path d="M19 -92 L74 -92 L77 -80 L19 -80 Z" fill="{B30}"/>'
    # A-frame at stern
    b+=f'<line x1="-140" y1="-27" x2="-162" y2="-88"/><line x1="-112" y1="-28" x2="-162" y2="-88"/><line x1="-151" y1="-58" x2="-128" y2="-56"/>'
    # hull
    b+=f'<path d="M-150 -26 L150 -36 L128 14 L-142 14 Z" fill="#FFFFFF"/>'
    b+=f'<path d="M-144.8 0 L134.2 0 L130.6 8 L-143.2 8 Z" fill="{T30}" stroke="none"/><path d="M-144.8 0 L134.2 0 M-143.2 8 L130.6 8" stroke="{TEAL}" stroke-width="1.6"/>'
    b+=f'<path d="M-150 -26 L150 -36 L128 14 L-142 14 Z"/>'
    # deck rail
    b+='</g>'
    if water:
        w=f'<g fill="none" stroke="{TEAL}" stroke-width="2.4" stroke-linecap="round">'
        w+=f'<path d="{wavepath(-214,-172,4)}"/><path d="{wavepath(140,212,4)}"/>'
        w+=f'<path d="{wavepath(-200,200,24,4,26)}" stroke-opacity="0.5"/>'
        w+='</g>'
        # cable + CTD rosette
        r=f'<g fill="none" stroke="{GREEN}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">'
        r+=f'<line x1="-162" y1="-88" x2="-162" y2="60" stroke-dasharray="2 7"/>'
        r+=f'<rect x="-178" y="62" width="32" height="40" rx="3" fill="{G30}"/>'
        for x in (-170,-162,-154): r+=f'<line x1="{x}" y1="68" x2="{x}" y2="96"/>'
        r+='</g>'
        b=w+b+r
    return b
out=sys.argv[1]
for name,kw in [('research-vessel',dict()),('research-vessel-plain',dict(water=False))]:
    open(f'{out}/{name}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-2000 -2000 4000 4000"><defs></defs><g id="c">{vessel(**kw)}</g></svg>')
