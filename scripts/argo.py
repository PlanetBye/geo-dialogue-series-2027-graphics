import sys,os,math
sys.path.insert(0,os.path.dirname(__file__))
from optb import BLUE,TEAL,GREEN,T30,B30,G30,f
def wavepath(x0,x1,y,amp=5,per=30):
    pts=[(x,y+amp*math.sin((x-x0)/per*2*math.pi)) for x in range(int(x0),int(x1)+1,2)]
    return 'M'+' L'.join(f'{f(a)} {f(b)}' for a,b in pts)
def argo(water=True, profile=True):
    b=f'<g fill="none" stroke="{BLUE}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">'
    # antenna + tip
    b+=f'<line x1="7" y1="-40" x2="7" y2="-118"/><circle cx="7" cy="-122" r="4" fill="{T30}"/>'
    # CTD sensor head
    b+=f'<rect x="-15" y="-62" width="11" height="24" rx="2" fill="{B30}"/><line x1="-9.5" y1="-62" x2="-9.5" y2="-70"/>'
    # hull with dome top
    b+=f'<path d="M-19 -22 A19 19 0 0 1 19 -22 L19 196 Q19 206 9 206 L-9 206 Q-19 206 -19 196 Z" fill="#FFFFFF"/>'
    # collar band + bottom band
    b+=f'<rect x="-19" y="36" width="38" height="16" fill="{B30}"/>'
    b+=f'<rect x="-19" y="176" width="38" height="10" fill="{T30}"/>'
    # damping disc
    b+=f'<ellipse cx="0" cy="128" rx="48" ry="7" fill="{T30}" stroke="{TEAL}"/>'
    b+='</g>'
    if water:
        w=f'<g fill="none" stroke="{TEAL}" stroke-width="2.4" stroke-linecap="round">'
        w+=f'<path d="{wavepath(-100,-26,0)}"/><path d="{wavepath(26,100,0)}"/>'
        w+=f'<path d="{wavepath(-80,-30,14,4,26)}" stroke-opacity="0.5"/><path d="{wavepath(30,80,14,4,26)}" stroke-opacity="0.5"/>'
        w+='</g>'
        b=w+b
    if profile:
        p=f'<g fill="none" stroke="{GREEN}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">'
        p+=f'<line x1="78" y1="40" x2="78" y2="196" stroke-dasharray="2 9"/>'
        p+=f'<path d="M71 50 L78 38 L85 50"/><path d="M71 186 L78 198 L85 186"/>'
        p+='</g>'
        b+=p
    return b
out=sys.argv[1]
for name,kw in [('argo-float',dict()),('argo-float-plain',dict(water=False,profile=False))]:
    open(f'{out}/{name}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-2000 -2000 4000 4000"><defs></defs><g id="c">{argo(**kw)}</g></svg>')
