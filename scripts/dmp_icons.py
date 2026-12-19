import sys,os,math
B='#005EA9'; S='#B3D3CD'; W='#FFFFFF'
SW=3.8
def g(body,extra=''): return f'<g fill="none" stroke="{B}" stroke-width="{SW}" stroke-linecap="round" stroke-linejoin="round" {extra}>{body}</g>'
def wave(x0,x1,y,amp=4,per=22):
    pts=[(x,y+amp*math.sin((x-x0)/per*2*math.pi)) for x in range(int(x0),int(x1)+1,2)]
    return 'M'+' L'.join(f'{a:.1f} {b:.1f}' for a,b in pts)
G={}
# 1 satellite
b=f'<rect x="-11" y="-15" width="22" height="30" rx="4" fill="{W}"/>'
for s in (-1,1):
    x0=-62 if s<0 else 20
    b+=f'<line x1="{11*s}" y1="0" x2="{20*s}" y2="0"/><rect x="{x0}" y="-12" width="42" height="24" rx="2" fill="{S}"/><line x1="{x0+21}" y1="-12" x2="{x0+21}" y2="12"/>'
b+=f'<circle cx="0" cy="23" r="5" fill="{S}"/>'
G['satellite']=g(b,'transform="rotate(-28) scale(1.12)" stroke-width="3.4"')
# 2 drone
b=f'<rect x="-18" y="-6" width="36" height="16" rx="6" fill="{S}"/>'
for s in (-1,1):
    b+=f'<line x1="{14*s}" y1="-4" x2="{42*s}" y2="-14"/><line x1="{42*s}" y1="-14" x2="{42*s}" y2="-20"/><ellipse cx="{42*s}" cy="-22" rx="17" ry="3.5"/>'
b+=f'<line x1="-9" y1="10" x2="-13" y2="22"/><line x1="9" y1="10" x2="13" y2="22"/><circle cx="0" cy="17" r="4.5" fill="{W}"/>'
G['drone']=g(b,'transform="translate(0 2) scale(1.18)" stroke-width="3.3"')
# 3 in-situ station
b=f'<line x1="0" y1="-46" x2="0" y2="50"/><line x1="0" y1="26" x2="-20" y2="50"/><line x1="0" y1="26" x2="20" y2="50"/>'
b+=f'<line x1="-20" y1="-46" x2="20" y2="-46"/><path d="M-20 -46 a6 6 0 0 0 0 -10"/><path d="M20 -46 a6 6 0 0 1 0 -10"/>'
b+=f'<rect x="-26" y="-20" width="16" height="22" rx="3" fill="{S}"/><line x1="-10" y1="-9" x2="0" y2="-9"/>'
b+=f'<path d="M4 -2 L36 -12 L40 6 L8 16 Z" fill="{S}"/>'
G['in-situ-station']=g(b,'transform="translate(2 0) scale(1.1)" stroke-width="3.5"')
# 4 research vessel
b=f'<line x1="14" y1="-30" x2="14" y2="-48"/><line x1="7" y1="-42" x2="21" y2="-42"/>'
b+=f'<path d="M-2 -14 L-2 -30 L26 -30 L30 -14" fill="{W}"/><rect x="-16" y="-14" width="50" height="18" rx="2" fill="{W}"/>'
b+=f'<line x1="-48" y1="4" x2="-58" y2="-26"/><line x1="-34" y1="4" x2="-58" y2="-26"/>'
b+=f'<path d="M-54 4 L56 0 L44 26 L-50 26 Z" fill="{S}"/>'
b+=f'<path d="{wave(-52,52,38)}"/>'
G['research-vessel']=g(b,'transform="translate(0 4)"')
# 5 argo float
b=f'<line x1="4" y1="-30" x2="4" y2="-54"/><rect x="-11" y="-44" width="8" height="14" rx="2" fill="{S}"/>'
b+=f'<path d="M-11 -24 A11 11 0 0 1 11 -24 L11 48 Q11 54 5 54 L-5 54 Q-11 54 -11 48 Z" fill="{W}"/>'
b+=f'<rect x="-11" y="-2" width="22" height="10" fill="{S}"/><ellipse cx="0" cy="30" rx="26" ry="5" fill="{S}"/>'
b+=f'<path d="{wave(-52,-17,-12,3.5,18)}"/><path d="{wave(17,52,-12,3.5,18)}"/>'
G['argo-float']=g(b,'transform="translate(0 -2)"')
# 6 data layers
b=''
for k,fill in [(2,W),(1,W),(0,S)]:
    y=-14+k*16
    b+=f'<path d="M0 {y-20} L50 {y} L0 {y+20} L-50 {y} Z" fill="{fill}"/>'
G['data-layers']=g(b,'transform="translate(0 0)"')
# 7 globe (with orbit)
b=f'<path d="M-60 6 A62 18 -18 0 1 52 -30" stroke="{S}" stroke-width="7"/>'
b+=f'<circle cx="0" cy="0" r="40" fill="{W}"/><ellipse cx="0" cy="0" rx="16" ry="40"/><line x1="-40" y1="0" x2="40" y2="0"/>'
b+=f'<path d="M-34 -20 Q0 -14 34 -20"/><path d="M-34 20 Q0 26 34 20"/>'
b+=f'<path d="M52 -30 A62 18 -18 0 1 -60 6" stroke="{S}" stroke-width="7" stroke-dasharray="0" />'
b+=f'<circle cx="52" cy="-30" r="6" fill="{B}" stroke="none"/>'
# make front half of orbit pass in front of globe: redraw lower arc after globe
G['globe']=g(b)
# 8 network
P=[(-44,16),(-16,-30),(12,8),(38,-24),(46,26)]
b=''
for a,c in [(0,1),(1,2),(0,2),(2,3),(2,4),(3,4)]:
    b+=f'<line x1="{P[a][0]}" y1="{P[a][1]}" x2="{P[c][0]}" y2="{P[c][1]}"/>'
for x,y in P: b+=f'<circle cx="{x}" cy="{y}" r="8" fill="{S}"/>'
G['network']=g(b)
# 9 data stream
b=f'<path d="{wave(-52,30,0,9,60)}" stroke="{S}" stroke-width="13"/>'
b+=f'<path d="M26 -18 L50 0 L26 18 Z" fill="{S}" stroke="none"/>'
b+=f'<path d="{wave(-52,40,-20,9,60)}"/><path d="{wave(-52,40,20,9,60)}"/>'
G['data-stream']=g(b)
# 10 hub (core node)
b=''
for k in range(6):
    a=math.radians(k*60-90); x,y=44*math.cos(a),44*math.sin(a)
    b+=f'<line x1="{16*math.cos(a):.1f}" y1="{16*math.sin(a):.1f}" x2="{x-8*math.cos(a):.1f}" y2="{y-8*math.sin(a):.1f}"/><circle cx="{x:.1f}" cy="{y:.1f}" r="8" fill="{W}"/>'
b+=f'<circle cx="0" cy="0" r="16" fill="{S}"/><circle cx="0" cy="0" r="5" fill="{B}" stroke="none"/>'
G['core-node']=g(b)
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
for k,v in G.items():
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-104 -104 208 208" width="208" height="208"><circle cx="0" cy="0" r="99" fill="{W}" stroke="{B}" stroke-width="5"/>{v}</svg>'
    open(f'{out}/{k}.svg','w').write(svg)
print(len(G))
